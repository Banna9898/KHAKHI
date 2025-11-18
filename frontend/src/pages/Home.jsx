import React, {useEffect, useState} from 'react'
import API from '../api'
import { Link } from 'react-router-dom'

export default function Home(){
  const [topics,setTopics]=useState([])
  useEffect(()=>{ API.get('/topics/').then(r=>setTopics(r.data)).catch(()=>{}) },[])
  return (<div className="container">
    <div className="card">
      <h1>CBT Exams</h1>
      <p className="muted">Browse exams by topic and take tests. Default admin: admin@cbt.com / admin123</p>
      <div style={{marginTop:12}}>
        <Link to='/login' className="btn" style={{marginRight:8}}>Login</Link>
        <Link to='/register' className="btn" style={{background:'#0ea5a4'}}>Register</Link>
      </div>
      <h2 style={{marginTop:20}}>Topics</h2>
      <ul>{topics.map(t=> <li key={t.id}><b>{t.title}</b> — {t.description || ''} — <Link to={'/dashboard'}>View</Link></li>)}</ul>
    </div>
  </div>)
}
