import React, {useEffect, useState} from 'react'
import API from '../api'

export default function AdminPanel(){
  const [users,setUsers]=useState([]); const [topics,setTopics]=useState([]); const [exams,setExams]=useState([])
  const [title,setTitle]=useState(''); const [desc,setDesc]=useState('')
  useEffect(()=>{ load() },[])
  function load(){ API.get('/users/').then(r=>setUsers(r.data)).catch(()=>{}); API.get('/topics/').then(r=>setTopics(r.data)).catch(()=>{}); API.get('/exams/').then(r=>setExams(r.data)).catch(()=>{}) }
  async function addTopic(){ await API.post('/topics/', { title, description: desc }); setTitle(''); setDesc(''); load() }
  async function approve(u){ await API.post('/users/'+u.id+'/approve'); load() }
  return (<div className='container'><div className='card'>
    <h2>Admin Panel</h2>
    <h3>Users</h3>
    <ul>{users.map(u=> <li key={u.id}>{u.name} — {u.email} — {u.approved} <button onClick={()=>approve(u)} className='btn' style={{marginLeft:8}}>Approve</button></li>)}</ul>
    <h3>Create Topic</h3>
    <input placeholder='title' value={title} onChange={e=>setTitle(e.target.value)} /> <br/>
    <input placeholder='description' value={desc} onChange={e=>setDesc(e.target.value)} /> <br/>
    <button className='btn' onClick={addTopic}>Create</button>
    <h3>Exams</h3>
    <ul>{exams.map(ex=> <li key={ex.id}>{ex.title} — {ex.duration_minutes} min</li>)}</ul>
  </div></div>)
}
