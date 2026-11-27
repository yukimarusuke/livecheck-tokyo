// Loads free photos and short descriptions from Wikipedia / Wikimedia Commons in the visitor's browser.
(function(){
function esc(s){var d=document.createElement('div');d.textContent=s||'';return d.innerHTML;}
function strip(h){var d=document.createElement('div');d.innerHTML=h||'';return (d.textContent||'').trim();}
function credit(file){
 var u='https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=extmetadata&format=json&origin=*&titles='+encodeURIComponent('File:'+file);
 return fetch(u).then(function(r){return r.json();}).then(function(j){
  var p=j&&j.query&&j.query.pages;if(!p)return null;var k=Object.keys(p)[0];if(k<0||!p[k].imageinfo)return null;
  var m=p[k].imageinfo[0].extmetadata||{};var lic=m.LicenseShortName&&m.LicenseShortName.value;if(!lic)return null;
  return {artist:strip(m.Artist&&m.Artist.value).slice(0,60)||'Unknown',lic:lic,page:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(file)};
 }).catch(function(){return null;});
}
function summary(title){
 return fetch('https://en.wikipedia.org/api/rest_v1/page/summary/'+encodeURIComponent(title.replace(/ /g,'_'))).then(function(r){return r.ok?r.json():null;}).catch(function(){return null;});
}
function okImage(src){return src&&!/\.svg|map|flag|emblem|symbol|logo|location|seal/i.test(src);}
var heroDone=false;
document.querySelectorAll('[data-wiki]').forEach(function(card){
 summary(card.getAttribute('data-wiki')).then(function(s){
  if(!s||s.type==='disambiguation'){card.remove();return;}
  var img=s.thumbnail&&s.thumbnail.source, orig=s.originalimage&&s.originalimage.source;
  card.querySelector('.st').textContent=s.title;
  var ex=(s.extract||'').split('. ')[0];card.querySelector('.sx').textContent=ex?ex.replace(/\.$/,'')+'.':'';
  card.querySelector('.sl').href=s.content_urls&&s.content_urls.desktop?s.content_urls.desktop.page:'#';
  if(!okImage(orig)){card.querySelector('.si').remove();card.hidden=false;return;}
  var file=decodeURIComponent(orig.split('/').pop());
  credit(file).then(function(c){
   if(!c){card.querySelector('.si').remove();card.hidden=false;return;}
   var im=card.querySelector('.si img');im.src=img;im.alt=s.title;
   card.querySelector('.sc').innerHTML='Photo: '+esc(c.artist)+', <a href="'+c.page+'" target="_blank" rel="noopener">'+esc(c.lic)+'</a>';
   card.hidden=false;
   if(!heroDone){var h=document.getElementById('heroimg');if(h){heroDone=true;h.style.backgroundImage='url("'+orig.replace(/"/g,'')+'")';h.classList.add('has');
    var hc=document.getElementById('herocredit');hc.innerHTML=esc(s.title)+' · Photo: '+esc(c.artist)+', <a href="'+c.page+'" target="_blank" rel="noopener">'+esc(c.lic)+'</a>';}}
  });
 });
});
})();
