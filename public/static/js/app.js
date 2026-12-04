// assistant
const bot = document.getElementById('bot'), openBtn = document.getElementById('botOpen');
const log = document.getElementById('log'), input = document.getElementById('botInput');
function toggleBot(show){
  bot.classList.toggle('open', show); openBtn.style.display = show ? 'none' : '';
  openBtn.setAttribute('aria-expanded', show);
  if(show) input.focus(); else openBtn.focus();
}
openBtn.onclick = ()=>toggleBot(true);
document.getElementById('botClose').onclick = ()=>toggleBot(false);
document.addEventListener('keydown', e=>{ if(e.key==='Escape' && bot.classList.contains('open')) toggleBot(false); });

function addMsg(text, cls){
  const d = document.createElement('div'); d.className = 'msg ' + cls; d.textContent = text;
  log.appendChild(d); log.scrollTop = log.scrollHeight;
}
async function ask(text){
  addMsg(text, 'me');
  try{
    const res = await fetch(bot.dataset.url, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({message:text})});
    const data = await res.json();
    addMsg(data.reply, 'bot-m');
  }catch(err){
    addMsg('The assistant is unavailable right now. Please try again shortly.', 'bot-m');
  }
}
document.getElementById('botForm').onsubmit = e=>{
  e.preventDefault(); const v = input.value.trim(); if(!v) return; input.value = ''; ask(v);
};
document.getElementById('quick').onclick = e=>{ if(e.target.tagName==='BUTTON') ask(e.target.textContent); };
