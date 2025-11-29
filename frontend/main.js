const API_BASE = (location.hostname === "localhost" ? "http://localhost:5001" : `${location.protocol}//${location.hostname}:5001`);

async function apiPost(path, formOrJson, isForm=false, token=null) {
  const url = `${API_BASE}${path}`;
  const headers = {};
  if(!isForm) headers['Content-Type'] = 'application/json';
  if(token) headers['Authorization'] = `Bearer ${token}`;
  const body = isForm ? formOrJson : JSON.stringify(formOrJson);
  const resp = await fetch(url, {method: 'POST', headers, body});
  return resp.json();
}

async function apiGet(path, token=null) {
  const url = `${API_BASE}${path}`;
  const headers = {};
  if(token) headers['Authorization'] = `Bearer ${token}`;
  const resp = await fetch(url, {method: 'GET', headers});
  return resp.json();
}

// AUTH helpers
function saveToken(t){ localStorage.setItem('cv_token', t); }
function getToken(){ return localStorage.getItem('cv_token'); }
