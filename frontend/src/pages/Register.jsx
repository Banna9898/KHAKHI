import React, {useState} from 'react'
import API from '../api'
import { useNavigate } from 'react-router-dom'

export default function Register(){ 
  const [name,setName]=useState(''); const [email,setEmail]=useState(''); const [mobile,setMobile]=useState(''); const [password,setPassword]=useState('')
  const nav = useNavigate()
  async function doReg(e){ e.preventDefault(); try{
    await API.post('/users/', { name, email, mobile, password })
    alert('Registered — wait for approval. Login after approval.')
    nav('/login')
  }catch(err){ alert('Register failed: '+(err?.response?.data||err.message)) } }
  return (<div className="container"><div className="card">
    <h2>Register</h2>
    <form onSubmit={doReg}>
      <input placeholder='Full name' value={name} onChange={e=>setName(e.target.value)} /><br/>
      <input placeholder='Mobile' value={mobile} onChange={e=>setMobile(e.target.value)} /><br/>
      <input placeholder='Email' value={email} onChange={e=>setEmail(e.target.value)} /><br/>
      <input placeholder='Password' type='password' value={password} onChange={e=>setPassword(e.target.value)} /><br/>
      <button className='btn' style={{marginTop:8}}>Register</button>
    </form>
  </div></div>)
}
