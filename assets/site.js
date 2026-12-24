const b=document.querySelector('.ouvrir'),m=document.querySelector('.menu');
const etat=v=>{m.classList.toggle('vu',v);b.setAttribute('aria-expanded',v);b.textContent=v?'Fermer':'Menu'};
b.addEventListener('click',()=>etat(!m.classList.contains('vu')));
m.addEventListener('click',e=>{if(e.target.closest('a'))etat(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('vu')){etat(false);b.focus()}});
