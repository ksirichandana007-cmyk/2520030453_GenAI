import hashlib, secrets, time
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel, Field
from . import db

router = APIRouter(prefix="/api")
class Creds(BaseModel):
    username: str = Field(pattern=r"^[A-Za-z0-9_.-]{3,30}$")
    password: str = Field(min_length=8, max_length=100)

def digest(password, salt): return hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=2**14, r=8, p=1).hex()
def sha(t): return hashlib.sha256(t.encode()).hexdigest()

def start_session(name):
    token = secrets.token_urlsafe(32)
    db.users().update_one({"_id": name}, {"$set": {"token": sha(token), "expires": time.time() + 86400}})
    return {"token": token, "username": name}

def current_user(authorization: str = Header(default="")):
    token = authorization.removeprefix("Bearer ")
    try: u = db.users().find_one({"token": sha(token), "expires": {"$gt": time.time()}}) if token else None
    except Exception: raise HTTPException(503, "Database unavailable")
    if not u: raise HTTPException(401, "Please sign in again")
    return u["_id"]

@router.post("/register")
def register(c: Creds):
    name, salt = c.username.lower(), secrets.token_hex(16)
    try:
        if db.users().find_one({"_id": name}): raise HTTPException(409, "That username is taken")
        db.users().insert_one({"_id": name, "salt": salt, "hash": digest(c.password, salt)})
        return start_session(name)
    except HTTPException: raise
    except Exception: raise HTTPException(503, "Database unavailable")

@router.post("/login")
def login(c: Creds):
    try: u = db.users().find_one({"_id": c.username.lower()})
    except Exception: raise HTTPException(503, "Database unavailable")
    if not u or not secrets.compare_digest(u["hash"], digest(c.password, u["salt"])):
        raise HTTPException(401, "Wrong username or password")
    return start_session(u["_id"])

@router.post("/logout")
def logout(authorization: str = Header(default="")):
    db.users().update_one({"token": sha(authorization.removeprefix("Bearer "))}, {"$unset": {"token": "", "expires": ""}})
    return {"ok": True}
