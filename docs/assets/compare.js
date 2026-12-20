(function(){
var wa=document.getElementById('wa'),wb=document.getElementById('wb'),sal=document.getElementById('csal'),age=document.getElementById('cage');if(!wa)return;
function yen(n){return (n<0?'−':'')+'¥'+Math.abs(Math.round(n)).toLocaleString('en-US');}
function set(id,h){document.getElementById(id).innerHTML=h;}
var q=new URLSearchParams(location.search),keys=Object.keys(CD);
wa.value=CD[q.get('a')]?q.get('a'):'shinjuku'; wb.value=CD[q.get('b')]?q.get('b'):'nakano';
try{var s=localStorage.getItem('lc_sal'); if(s&&!q.get('s')) sal.value=Number(s).toLocaleString('en-US');}catch(e){}
try{age.value=localStorage.getItem('lc_age')==='40'?'40':'';}catch(e){}
function run(){
 var w=parseInt((sal.value||'').replace(/[^0-9]/g,''),10)||0,r=calc(w,{age40:age.value==='40'});
 set('ckeep','Take-home in any ward: <b>'+yen(r.y1)+'</b> in year 1, <b>'+yen(r.y2)+'</b> from year 2 (resident tax starts).');
 var A=CD[wa.value],B=CD[wb.value];
 [['a',A,B,wa.value],['b',B,A,wb.value]].forEach(function(t){var p=t[0],x=t[1],o=t[2];
  set('h'+p,x.en+'<br><span style="font-weight:400;font-size:13px">'+x.ja+'</span>');
  var d=x.rent-o.rent; set(p+'_rent',yen(x.rent)+(d!==0&&t[1]!==t[2]?'<br><span style="font-size:13px;color:#3D4454">'+yen(Math.abs(d))+(d>0?' more':' less')+' than '+o.en+'</span>':''));
  var l1=r.y1-x.rent,l2=r.y2-x.rent; set(p+'_left','<span'+(l1<0?' style="color:#B3261E"':'')+'>'+yen(l1)+'</span> / <span'+(l2<0?' style="color:#B3261E"':'')+'>'+yen(l2)+'</span>');
  set(p+'_cr',x.cr.toFixed(1));
  Object.keys(x.cb).forEach(function(k){set(p+'_'+k,x.cb[k].toFixed(2));});
  set(p+'_fp',x.fp.toFixed(1)+'%<br><span style="font-size:13px;color:#3D4454">'+x.foreign.toLocaleString('en-US')+' people</span>');
  set(p+'_pop',x.pop.toLocaleString('en-US'));
  set(p+'_link','<a href="ward/'+t[3]+'.html">'+x.en+' page →</a>');
 });
 try{history.replaceState(null,'','?a='+wa.value+'&b='+wb.value);}catch(e){}
 try{localStorage.setItem('lc_sal',w);}catch(e){}
}
wa.addEventListener('change',run);wb.addEventListener('change',run);sal.addEventListener('input',run);age.addEventListener('change',function(){try{localStorage.setItem('lc_age',age.value);}catch(e){}run();});run();
})();
