import logging, secrets, time
from datetime import datetime, timezone
import httpx
from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from . import auth, db, guard, llm, rag
from .config import ROOT, env
from .router import route

app = FastAPI(title="Multilingual Helpdesk Model Router", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])
app.include_router(auth.router)
SID = r"^[A-Za-z0-9-]{8,64}$"
class Ask(BaseModel):
    message: str = Field(min_length=1, max_length=1500)
    session_id: str = Field(pattern=SID)
    private: bool = False

@app.post("/api/chat")
async def chat(q: Ask, user: str = Depends(auth.current_user)):
    start, info = time.perf_counter(), route(q.message, q.private)
    tier, lang = info["tier"], info["language"]
    tokens_in = tokens_out = 0; model = "none"; used = "none"; sources = []; error = False
    if guard.blocked(q.message):
        answer = guard.REFUSAL[lang]
    else:
        docs = rag.search(q.message); sources = [d["source"] for d in docs]
        context = "\n".join(f"[{d['source']}] {d['text']}" for d in docs) or "No matching notes. Say what you are unsure of."
        system = (ROOT/"prompts"/"system_v1.txt").read_text(encoding="utf-8").format(language=lang, context=context)
        # Sensitive (local) queries never get a hosted attempt. Others fall back to local.
        attempts = ["local"] if tier == "local" else [tier, "local"]
        for a in attempts:
            try:
                call = llm.local(system, q.message) if a == "local" else llm.hosted(a, system, q.message)
                answer, tokens_in, tokens_out, model = await call; used = a; break
            except Exception as e:
                logging.warning("%s model failed: %s", a, type(e).__name__)
        else:
            answer, error = guard.FALLBACK[lang], True
    cost = 0.0 if used in ("local","none") else (tokens_in*float(env("PRICE_IN","0")) + tokens_out*float(env("PRICE_OUT","0")))/1e6
    meta = {"tier": tier, "used": used, "model": model, "reason": info["reason"], "language": lang, "pii": info["pii"],
            "urgent": info["urgent"], "sources": sources, "tokens_in": tokens_in, "tokens_out": tokens_out,
            "cost": cost, "ms": round((time.perf_counter()-start)*1000), "error": error, "blocked": guard.blocked(q.message)}
    saved = True
    try:
        # Only masked text is stored; answers to sensitive queries are not stored.
        db.chats().insert_one({**meta, "user": user, "session_id": q.session_id, "time": datetime.now(timezone.utc),
            "question": info["masked"], "answer": "[not stored: sensitive]" if tier == "local" else answer})
    except Exception:
        saved = False
    return {"answer": answer, "saved": saved, **meta}

@app.get("/api/chats")
def chat_list(user: str = Depends(auth.current_user)):
    try: rows = list(db.chats().find({"user": user}, {"_id":0}).sort("time",1))
    except Exception: raise HTTPException(503, "Database unavailable")
    out = {}
    for r in rows:
        c = out.setdefault(r["session_id"], {"id": r["session_id"], "title": r["question"][:40]}); c["last"] = r["time"]
    return sorted(out.values(), key=lambda c: c["last"], reverse=True)

@app.get("/api/history/{sid}")
def history(sid: str, user: str = Depends(auth.current_user)):
    try: return list(db.chats().find({"user": user, "session_id": sid}, {"_id":0}).sort("time",1).limit(200))
    except Exception: raise HTTPException(503, "Database unavailable")

@app.delete("/api/history/{sid}")
def clear(sid: str, user: str = Depends(auth.current_user)):
    try: return {"deleted": db.chats().delete_many({"user": user, "session_id": sid}).deleted_count}
    except Exception: raise HTTPException(503, "Database unavailable")

@app.get("/api/stats")
def stats(x_admin_token: str = Header(default="")):
    if not secrets.compare_digest(x_admin_token.encode(), env("ADMIN_TOKEN","change-me").encode()):
        raise HTTPException(401, "Wrong admin token")
    try: rows = list(db.chats().find({}, {"_id":0}).sort("time",-1).limit(5000))
    except Exception: raise HTTPException(503, "Database unavailable")
    def count(k):
        out = {}
        for r in rows: out[r[k]] = out.get(r[k],0)+1
        return out
    ms = sorted(r["ms"] for r in rows)
    pct = lambda p: ms[min(len(ms)-1, int(p*len(ms)))] if ms else 0
    return {"total": len(rows), "routes": count("tier"), "served": count("used"), "languages": count("language"),
        "cost": sum(r["cost"] for r in rows), "tokens": sum(r["tokens_in"]+r["tokens_out"] for r in rows),
        "p50": pct(.5), "p95": pct(.95), "errors": sum(r["error"] for r in rows), "blocked": sum(r["blocked"] for r in rows),
        "latency": {t: round(sum(x)/len(x)) for t in ("local","fast","economy") if (x:=[r["ms"] for r in rows if r["used"]==t])},
        "recent": [{k:r[k] for k in ("question","tier","used","ms")} for r in rows[:10]]}

@app.get("/api/health")
async def health():
    try: db.client.admin.command("ping"); mongo = True
    except Exception: mongo = False
    try:
        async with httpx.AsyncClient(timeout=3) as c:
            names = [m["name"] for m in (await c.get(env("OLLAMA_URL","http://localhost:11434")+"/api/tags")).json()["models"]]
        ollama = env("LOCAL_MODEL","qwen2.5:7b") in names
    except Exception: ollama = False
    return {"mongo": mongo, "ollama": ollama, "hosted_key": bool(env("HOSTED_API_KEY"))}
