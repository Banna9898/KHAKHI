import axios from 'axios'
const base = import.meta.env.VITE_API_URL || 'http://localhost:8000'
const API = axios.create({ baseURL: base })
API.interceptors.request.use(cfg=>{
  const t = localStorage.getItem('token')
  if(t) cfg.headers.Authorization = 'Bearer '+t
  return cfg
})
export default API
