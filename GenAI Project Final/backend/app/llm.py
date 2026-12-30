import httpx
from .config import env
async def local(system, user):
    async with httpx.AsyncClient(timeout=180) as c:
        r = await c.post(env("OLLAMA_URL","http://localhost:11434") + "/api/chat", json={
            "model": env("LOCAL_MODEL","qwen2.5:7b"), "stream": False,
            "messages": [{"role":"system","content":system},{"role":"user","content":user}],
            "options": {"temperature": float(env("TEMPERATURE","0.2")), "top_p": float(env("TOP_P","0.9")), "num_predict": 500}})
        r.raise_for_status(); d = r.json()
    return d["message"]["content"], d.get("prompt_eval_count",0), d.get("eval_count",0), env("LOCAL_MODEL","qwen2.5:7b")
async def hosted(tier, system, user):
    key = env("HOSTED_API_KEY")
    if not key or env("KILL_SWITCH","false").lower() == "true": raise RuntimeError("hosted disabled")
    model = env("FAST_MODEL" if tier == "fast" else "ECONOMY_MODEL", "openai/gpt-oss-20b")
    body = {"model": model, "temperature": float(env("TEMPERATURE","0.2")), "top_p": float(env("TOP_P","0.9")),
            "max_tokens": 700 if tier == "fast" else 1000,
            "messages": [{"role":"system","content":system},{"role":"user","content":user}]}
    if "gpt-oss" in model: body["reasoning_effort"] = "low"
    async with httpx.AsyncClient(timeout=20 if tier == "fast" else 45) as c:
        r = await c.post(env("HOSTED_URL") + "/chat/completions", json=body, headers={"Authorization": f"Bearer {key}"})
        r.raise_for_status(); d = r.json()
    text = d["choices"][0]["message"]["content"]
    if not text: raise RuntimeError("empty reply")
    u = d.get("usage", {})
    return text, u.get("prompt_tokens",0), u.get("completion_tokens",0), model
