// Keep these lists in sync with `keywords` and `sentiment_keywords` in routes.py
const CATS = { Theft:['stole','robbed','theft'], Vandalism:['vandalized','damaged'], Assault:['assaulted','hit'], Cybercrime:['hacked','scam'] };
const URGENT = ['urgent','immediately','help'];
const story = document.getElementById('story'), cat = document.getElementById('cat'), urg = document.getElementById('urg');
const urgBox = document.getElementById('urgBox'), chips = [...document.querySelectorAll('#chips li')];

function classify(){
  const t = story.value.toLowerCase().trim();
  if(!t){ cat.textContent = urg.textContent = 'Waiting…'; urgBox.classList.remove('urgent'); chips.forEach(c=>c.classList.remove('on')); return; }
  let found = 'Uncategorized';
  for(const k in CATS){ if(CATS[k].some(w=>t.includes(w))){ found = k; break; } }
  const isUrgent = URGENT.some(w=>t.includes(w));
  cat.textContent = found;
  urg.textContent = isUrgent ? 'Urgent' : 'Routine';
  urgBox.classList.toggle('urgent', isUrgent);
  chips.forEach(c=>c.classList.toggle('on', c.dataset.c === found));
}
story.addEventListener('input', classify);
story.addEventListener('focus', ()=>story.select());

// one-time demo: type an example, then wait for the visitor
(function(){
  const demo = 'Someone stole my phone near the bus stand. Please help immediately.';
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){ story.value = demo; classify(); return; }
  let i = 0, stop = false;
  story.addEventListener('pointerdown', ()=>{ stop = true; }, {once:true});
  story.addEventListener('keydown', ()=>{ stop = true; }, {once:true});
  (function tick(){
    if(stop || i > demo.length) return;
    story.value = demo.slice(0, i++); classify();
    setTimeout(tick, 38);
  })();
})();
