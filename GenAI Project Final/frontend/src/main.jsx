import React, { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './style.css'
const NAMES = { local: 'Local', fast: 'Fast', economy: 'Economy', none: 'No model' }
const read = () => { try { return JSON.parse(localStorage.getItem('auth')) } catch { return null } }
async function api(url, { body, method, headers } = {}) {
  const auth = read()
  const r = await fetch(url, { method: method || (body ? 'POST' : 'GET'), body: body && JSON.stringify(body),
    headers: { 'Content-Type': 'application/json', ...(auth && { Authorization: 'Bearer ' + auth.token }), ...headers } })
  const d = await r.json().catch(() => ({}))
  if (r.status === 401 && auth && !headers) { localStorage.removeItem('auth'); location.reload() }
  if (!r.ok) throw new Error(typeof d.detail === 'string' ? d.detail : r.status === 422 ? 'Username: 3 to 30 letters or numbers. Password: at least 8 characters.' : 'Cannot reach the server. Check that the backend is running.')
  return d
}
function Login({ onDone }) {
  const [mode, setMode] = useState('login'), [username, setU] = useState(''), [password, setP] = useState(''), [err, setErr] = useState('')
  async function submit(e) {
    e.preventDefault(); setErr('')
    try { const a = await api('/api/' + mode, { body: { username, password } }); localStorage.setItem('auth', JSON.stringify(a)); onDone(a) }
    catch (x) { setErr(x.message) }
  }
  return <div className="login"><form onSubmit={submit}>
    <div className="mark">स</div><h1>{mode === 'login' ? 'Welcome back' : 'Create your account'}</h1>
    <p>Sahayak answers public service questions in English, తెలుగు and हिन्दी.</p>
    <label>Username<input value={username} onChange={e => setU(e.target.value)} autoComplete="username" required /></label>
    <label>Password<input type="password" value={password} onChange={e => setP(e.target.value)} autoComplete={mode === 'login' ? 'current-password' : 'new-password'} minLength={8} required /></label>
    {err && <div className="err" role="alert">{err}</div>}
    <button className="primary">{mode === 'login' ? 'Sign in' : 'Create account'}</button>
    <button type="button" className="link" onClick={() => { setMode(mode === 'login' ? 'register' : 'login'); setErr('') }}>{mode === 'login' ? 'New here? Create an account' : 'Already registered? Sign in'}</button>
  </form></div>
}
const newId = () => crypto.randomUUID()
function Workspace({ user, onOut }) {
  const [chats, setChats] = useState([]), [sid, setSid] = useState(newId), [msgs, setMsgs] = useState([]), [page, setPage] = useState('chat')
  const [text, setText] = useState(''), [priv, setPriv] = useState(false), [busy, setBusy] = useState(false), [err, setErr] = useState(''), [open, setOpen] = useState(false)
  const end = useRef(), current = useRef(sid)
  const refresh = () => api('/api/chats').then(setChats).catch(e => setErr(e.message))
  useEffect(() => { refresh() }, [])
  useEffect(() => { end.current?.scrollIntoView({ block: 'nearest' }) }, [msgs, busy])
  function show(id) { current.current = id; setSid(id); setMsgs([]); setErr(''); setPage('chat'); setOpen(false) }
  async function openChat(id) {
    show(id)
    try {
      const h = await api('/api/history/' + id)
      if (current.current === id) setMsgs(h.flatMap(m => [{ me: true, t: m.question }, { t: m.answer, m }]))
    } catch (e) { setErr(e.message) }
  }
  async function send(q = text) {
    if (!q.trim() || busy) return
    const id = sid; setMsgs(x => [...x, { me: true, t: q }]); setText(''); setBusy(true); setErr('')
    try {
      const m = await api('/api/chat', { body: { message: q, session_id: id, private: priv } })
      if (current.current === id) setMsgs(x => [...x, { t: m.answer, m }])
      if (!m.saved) setErr('This reply could not be saved. Check MongoDB.')
      refresh()
    } catch (e) { setErr(e.message); setText(q) }
    setBusy(false)
  }
  async function remove(id) {
    if (!window.confirm('Delete this chat?')) return
    try { await api('/api/history/' + id, { method: 'DELETE' }); if (id === sid) show(newId()); refresh() } catch (e) { setErr(e.message) }
  }
  const signOut = () => api('/api/logout', { method: 'POST' }).catch(() => {}).finally(() => { localStorage.removeItem('auth'); onOut() })
  return <div className="app">
    <aside className={open ? 'open' : ''}>
      <b className="brand">Sahayak</b>
      <button className="primary" onClick={() => show(newId())}>New chat</button>
      <div className="list"><small>Your chats</small>
        {!chats.length && <p>Your conversations appear here.</p>}
        {chats.map(c => <div key={c.id} className={'item' + (c.id === sid && page === 'chat' ? ' on' : '')}><button onClick={() => openChat(c.id)}>{c.title}</button><button aria-label="Delete chat" onClick={() => remove(c.id)}>×</button></div>)}</div>
      <button onClick={() => { setPage('dash'); setOpen(false) }}>Dashboard</button>
      <div className="user"><span>{user}</span><button onClick={signOut}>Sign out</button></div>
    </aside>
    <main>
      <button className="menu" onClick={() => setOpen(!open)}>Menu</button>
      {page === 'dash' ? <Dashboard /> : <>
        <div className="log" aria-live="polite"><div className="col">
          {!msgs.length && <div className="hello"><h1>How can I help, {user}?</h1>{['How do I apply for an income certificate?', 'The scholarship deadline is today. How do I apply?', 'मेरा आधार XXXX-XXXX-1234 है। राशन कार्ड कैसे मिलेगा?'].map(s => <button key={s} onClick={() => send(s)}>{s}</button>)}</div>}
          {msgs.map((m, i) => <div key={i} className={m.me ? 'me' : 'bot'}>
            {m.m && <div className={'model ' + m.m.used}><b>{NAMES[m.m.used]}</b> {m.m.used !== 'none' && m.m.model}{m.m.used !== m.m.tier && m.m.used !== 'none' && ` (stood in for ${NAMES[m.m.tier]})`}</div>}
            <div className="text">{m.t}</div>
            {m.m && <small>{m.m.reason}. {(m.m.ms / 1000).toFixed(1)} s. ${m.m.cost.toFixed(6)}</small>}</div>)}
          {busy && <div className="bot">Thinking…</div>}<div ref={end} />
        </div></div>
        <form className="composer" onSubmit={e => { e.preventDefault(); send() }}>
          {err && <div className="err" role="alert">{err}</div>}
          <textarea rows={2} value={text} maxLength={1500} placeholder="Ask about a certificate, scheme or complaint" aria-label="Question" onChange={e => setText(e.target.value)} onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); send() } }} />
          <div><label><input type="checkbox" checked={priv} onChange={e => setPriv(e.target.checked)} /> Private mode (local model only)</label><button className="primary" disabled={busy || !text.trim()}>Send</button></div>
        </form></>}
    </main>
  </div>
}
function Bars({ title, data, unit = '' }) {
  const max = Math.max(1, ...Object.values(data))
  return <div className="card"><h3>{title}</h3>{!Object.keys(data).length && <p>No data yet.</p>}{Object.entries(data).map(([k, v]) => <div className="bar" key={k}><span>{NAMES[k] || k}</span><i style={{ width: v / max * 55 + '%' }} /><b>{v}{unit}</b></div>)}</div>
}
function Dashboard() {
  const [token, setToken] = useState(''), [s, setS] = useState(), [err, setErr] = useState('')
  const load = e => { e.preventDefault(); setErr(''); api('/api/stats', { headers: { 'x-admin-token': token } }).then(setS).catch(x => setErr(x.message)) }
  return <div className="log"><div className="col wide"><h1>Dashboard</h1>
    <form className="row" onSubmit={load}><input type="password" value={token} onChange={e => setToken(e.target.value)} placeholder="Admin token" aria-label="Admin token" /><button className="primary">{s ? 'Refresh' : 'Open'}</button></form>
    {err && <div className="err">{err}</div>}
    {s && <><div className="grid">{[['Questions', s.total], ['Estimated cost', '$' + s.cost.toFixed(5)], ['Tokens', s.tokens], ['p50 / p95 ms', `${s.p50} / ${s.p95}`], ['Errors', s.errors], ['Blocked', s.blocked]].map(([k, v]) => <div className="card" key={k}><h2>{v}</h2>{k}</div>)}</div>
      <div className="grid two"><Bars title="Routing decisions" data={s.routes} /><Bars title="Model that answered" data={s.served} /><Bars title="Languages" data={s.languages} /><Bars title="Average response time" data={s.latency} unit=" ms" /></div></>}
  </div></div>
}
function App() {
  const [auth, setAuth] = useState(read)
  return auth ? <Workspace user={auth.username} onOut={() => setAuth(null)} /> : <Login onDone={setAuth} />
}
createRoot(document.getElementById('root')).render(<App />)
