const b=document.querySelector('.ouvrir'),m=document.querySelector('.menu');
const etat=v=>{m.classList.toggle('vu',v);b.setAttribute('aria-expanded',v);b.textContent=v?'Fermer':'Menu'};
b.addEventListener('click',()=>etat(!m.classList.contains('vu')));
m.addEventListener('click',e=>{if(e.target.closest('a'))etat(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('vu')){etat(false);b.focus()}});

// Mouvement : rien n'est masqué sans JavaScript ni si l'utilisateur réduit les animations
if(matchMedia('(prefers-reduced-motion:no-preference)').matches&&'IntersectionObserver'in window){
  const puce=document.querySelector('.puce');
  if(puce){
    let fin=0;
    const relancer=()=>{if(performance.now()<fin)return;fin=performance.now()+5200;puce.classList.remove('courant');void puce.offsetWidth;puce.classList.add('courant')};
    setTimeout(()=>new IntersectionObserver(e=>{if(e[0].isIntersecting)relancer();else{puce.classList.remove('courant');fin=0}},{threshold:.25}).observe(puce),1500);
    puce.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')relancer()});
  }
  const cibles=[...document.querySelectorAll('.grille .planche,.grille .projet>img,.large .planche,.passions img,.deux img,.bloc>img,#parcours .lignes,.synoptique')];
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.remove('attend');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
  cibles.forEach(c=>{
    const liste=c.matches('.lignes,.synoptique');
    if(liste)[...c.children].forEach((x,i)=>x.style.setProperty('--d',i));
    else{c.classList.add('pose');const p=c.closest('.grille>*,.passions>*');if(p)c.style.setProperty('--d',[...p.parentNode.children].indexOf(p)%2)}
    if(c.getBoundingClientRect().top>innerHeight){c.classList.add('attend');io.observe(c)}
  });
}
