import React, {useEffect, useState, useRef} from 'react'
import API from '../api'
import { useParams } from 'react-router-dom'

export default function TakeExam(){
  const {id} = useParams(); const [data,setData]=useState(null); const [answers,setAnswers]=useState({}); const [timeLeft,setTimeLeft]=useState(0)
  const timerRef = useRef(null)

  useEffect(()=>{ API.get('/exams/'+id+'/take').then(r=>{ setData(r.data); setTimeLeft(r.data.exam.duration_minutes*60) }).catch(()=>{}) },[id])

  useEffect(()=>{
    if(!timeLeft) return
    timerRef.current = setInterval(()=> setTimeLeft(t=> t-1), 1000)
    return ()=> clearInterval(timerRef.current)
  },[timeLeft])

  useEffect(()=>{ if(timeLeft===0 && data){ submit() } },[timeLeft])

  if(!data) return <div className='container'><div className='card'>Loading...</div></div>

  const submit = async ()=>{
    const list = data.questions.map(q=> answers[q.id] ?? -1)
    const r = await API.post('/exams/attempts/', { exam_id: data.exam.id, answers: list }).catch(e=>{ alert('Submit failed'); return })
    if(r) alert('Score: '+r.data.score+'/'+r.data.total+' ('+r.data.percentage+'%)')
  }

  return (<div className='container'><div className='card'>
    <h2>{data.exam.title}</h2>
    <div>Time left: <b>{Math.floor(timeLeft/60)}:{String(timeLeft%60).padStart(2,'0')}</b></div>
    <div style={{display:'flex',gap:12,marginTop:12}}>
      <div style={{flex:1}}>
        {data.questions.map(q=> (<div key={q.id} style={{marginBottom:12,padding:8,border:'1px solid #eef'}}>
          <div><b>{q.text}</b></div>
          <div style={{marginTop:8}}>{q.options.map((o,idx)=>(<label key={idx} style={{display:'block'}}><input type='radio' name={'q'+q.id} onChange={()=>setAnswers(a=>({...a,[q.id]:idx}))}/> {o}</label>))}</div>
        </div>))}
        <button className='btn' onClick={submit}>Submit</button>
      </div>
      <div style={{width:180}}>
        <div className='card'><h3>Navigator</h3>
          {data.questions.map((q,i)=> <div key={q.id} style={{padding:6,background:answers[q.id]!==undefined?'#ecfeff':'transparent',borderRadius:6,marginBottom:6}}>{i+1}</div>)}
        </div>
      </div>
    </div>
  </div></div>)
}
