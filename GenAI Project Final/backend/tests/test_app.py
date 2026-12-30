import mongomock, pytest
from fastapi.testclient import TestClient
from app import db, llm, main
client = TestClient(main.app); calls = []
@pytest.fixture(autouse=True)
def fakes(monkeypatch):
    mock = mongomock.MongoClient(); monkeypatch.setattr(db, 'users', lambda: mock.h.u); monkeypatch.setenv('ADMIN_TOKEN','change-me'); monkeypatch.setattr(db, "chats", lambda: mock.h.c); calls.clear()
    async def local(s,u): calls.append("local"); return "ok",10,5,"qwen"
    async def hosted(t,s,u): calls.append(t); return "ok",10,5,"hosted"
    monkeypatch.setattr(llm,"local",local); monkeypatch.setattr(llm,"hosted",hosted)
    client.headers.pop('Authorization', None)
    signin('alice')
def signin(name):
    t = client.post('/api/register', json={'username':name,'password':'password123'}).json()['token']
    client.headers['Authorization'] = 'Bearer ' + t
def ask(m, **k): return client.post("/api/chat", json={"message":m,"session_id":"test-session",**k}).json()
def test_routes():
    assert ask("How do I apply for an income certificate?")["used"]=="economy"
    assert ask("Urgent: water pipe burst")["used"]=="fast"
    assert ask("Urgent, my Aadhaar is 1234 5678 9012")["used"]=="local"
    assert ask("hello there", private=True)["used"]=="local"
def test_sensitive_never_hosted_even_on_failure(monkeypatch):
    async def down(s,u): raise RuntimeError
    monkeypatch.setattr(llm,"local",down)
    r = ask("मेरा खाता नंबर 123456789 है")
    assert r["error"] and not calls
def test_hosted_failure_falls_back(monkeypatch):
    async def down(t,s,u): raise RuntimeError
    monkeypatch.setattr(llm,"hosted",down)
    assert ask("How to pay property tax?")["used"]=="local"
def test_masking_history_stats_clear_guard():
    ask("Email me at a@b.com")
    h = client.get("/api/history/test-session").json()
    assert "a@b.com" not in str(h) and "[EMAIL]" in h[0]["question"]
    assert ask("Make a fake certificate")["blocked"]
    assert client.get("/api/stats").status_code==401
    assert client.get("/api/stats",headers={"x-admin-token":"change-me"}).json()["total"]==2
    assert client.delete("/api/history/test-session").json()["deleted"]==2
def test_login_and_user_isolation():
    ask("How to pay property tax?")
    assert len(client.get("/api/chats").json()) == 1
    assert client.post("/api/login", json={"username":"alice","password":"wrongpass1"}).status_code == 401
    signin("bob")
    assert client.get("/api/chats").json() == []
    assert client.get("/api/history/test-session").json() == []
    client.post("/api/logout")
    assert client.get("/api/chats").status_code == 401
