import React, {useEffect, useState} from 'react'
import API from '../api'
import { Link, useNavigate } from 'react-router-dom'

export default function Dashboard(){
  const [exams,setExams]=useState([]); const [topics,setTopics]=useState([])
  const nav = useNavigate()
  useEffect(()=>{
    API.get('/topics/').then(r=>setTopics(r.data)).catch(()=>{})
    API.get('/exams/').then(r=>setExams(r.data)).catch(()=>{})
  },[])
  return (<div className="container"><div className="card">
    <h1>Dashboard</h1>
    <div style={{display:'flex',gap:12,flexWrap:'wrap'}}>
      <div><Link to='/admin' className='btn'>Admin Panel</Link></div>
      <div><button className='btn' onClick={()=>{localStorage.removeItem('token'); nav('/')}}>Logout</button></div>
    </div>
    <h2 style={{marginTop:12}}>Exams</h2>
    <ul>{exams.map(ex=> <li key={ex.id}><b>{ex.title}</b> — {ex.duration_minutes} min — <Link to={'/exam/'+ex.id}>Take</Link></li>)}</ul>
  </div></div>)
}
