(function(){
var Y2=false, sal=document.getElementById('sal'); if(!sal) return;
function yen(n){return (n<0?'−':'')+'¥'+Math.abs(Math.round(n)).toLocaleString('en-US');}
function run(){
 var w=parseInt((sal.value||'').replace(/[^0-9]/g,''),10)||0; var r=calc(w); var keep=Y2?r.y2:r.y1;
 document.getElementById('hi').textContent='−'+yen(r.health); document.getElementById('pe').textContent='−'+yen(r.pension);
 document.getElementById('em').textContent='−'+yen(r.emp); document.getElementById('it').textContent='−'+yen(r.itax);
 document.getElementById('rt').textContent=Y2?'−'+yen(r.rtax):'¥0'; document.getElementById('keep').textContent=yen(keep);
 document.getElementById('y2note').hidden=!Y2;
 var rent=parseInt(document.getElementById('calc').getAttribute('data-rent'),10);
 var left=document.getElementById('left'); if(left&&rent) left.textContent=yen(keep-rent);
 document.querySelectorAll('#wt tbody tr').forEach(function(tr){var c=tr.querySelector('.left');var v=keep-parseInt(tr.getAttribute('data-rent'),10);c.textContent=yen(v);c.setAttribute('data-v',v);c.style.color=v<0?'#B3261E':'';});
 try{localStorage.setItem('lc_sal',w);}catch(e){}
}
try{var s=localStorage.getItem('lc_sal'); if(s) sal.value=Number(s).toLocaleString('en-US');}catch(e){}
sal.addEventListener('input',run);
document.getElementById('b1').addEventListener('click',function(){Y2=false;this.classList.add('on');document.getElementById('b2').classList.remove('on');run();});
document.getElementById('b2').addEventListener('click',function(){Y2=true;this.classList.add('on');document.getElementById('b1').classList.remove('on');run();});
var dir={}; document.querySelectorAll('#wt th button').forEach(function(b){b.addEventListener('click',function(){
 var k=+b.getAttribute('data-k'),tb=document.querySelector('#wt tbody'),rows=[].slice.call(tb.rows);dir[k]=!dir[k];
 rows.sort(function(a,c){var x=a.cells[k],y=c.cells[k];if(k===0)return dir[k]?x.textContent.localeCompare(y.textContent):y.textContent.localeCompare(x.textContent);
  return (parseFloat(x.getAttribute('data-v'))-parseFloat(y.getAttribute('data-v')))*(dir[k]?1:-1);});rows.forEach(function(r){tb.appendChild(r);});});});
run();
})();
