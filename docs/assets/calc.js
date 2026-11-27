// Take-home calculator: Tokyo, Kyokai Kenpo, employee under 40, no dependents, FY2026 (R8) rates
const G=[[63000,58000],[73000,68000],[83000,78000],[93000,88000],[101000,98000],[107000,104000],[114000,110000],[122000,118000],[130000,126000],[138000,134000],[146000,142000],[155000,150000],[165000,160000],[175000,170000],[185000,180000],[195000,190000],[210000,200000],[230000,220000],[250000,240000],[270000,260000],[290000,280000],[310000,300000],[330000,320000],[350000,340000],[370000,360000],[395000,380000],[425000,410000],[455000,440000],[485000,470000],[515000,500000],[545000,530000],[575000,560000],[605000,590000],[635000,620000],[665000,650000],[695000,680000],[730000,710000],[770000,750000],[810000,790000],[855000,830000],[905000,880000],[955000,930000],[1005000,980000],[1055000,1030000],[1115000,1090000],[1175000,1150000],[1235000,1210000],[1295000,1270000],[1355000,1330000],[Infinity,1390000]];
function hyo(w){for(const [u,s] of G) if(w<u) return s;}

function half(x){const f=Math.floor(x);return (x-f)>0.5?f+1:f;}
function calc(w){
  const hs=hyo(w), ps=Math.min(Math.max(hs,88000),650000);
  const health=half(hs*0.0985/2), kodomo=half(hs*0.0023/2), pension=half(ps*0.183/2), emp=half(w*0.005);
  const si=health+kodomo+pension+emp;
  const A=w-si;
  let kyu; if(A<=158333)kyu=54167;else if(A<=299999)kyu=Math.ceil(A*0.3+6667);else if(A<=549999)kyu=Math.ceil(A*0.2+36667);else if(A<=708330)kyu=Math.ceil(A*0.1+91667);else kyu=162500;
  let kiso; if(A<=2120833)kiso=48334;else if(A<=2162499)kiso=40000;else if(A<=2204166)kiso=26667;else if(A<=2245833)kiso=13334;else kiso=0;
  const B=Math.max(0,A-kyu-kiso);
  let t; if(B<=162500)t=B*0.05105;else if(B<=275000)t=B*0.1021-8296;else if(B<=579166)t=B*0.2042-36374;else if(B<=750000)t=B*0.23483-54113;else if(B<=1500000)t=B*0.33693-130688;else if(B<=3333333)t=B*0.4084-237893;else t=B*0.45945-408061;
  const itax=Math.max(0,Math.round(t/10)*10);
  // resident tax (year 2+): same salary for the previous 12 months, no bonus
  const inc=w*12; let k;
  if(inc<=1900000)k=650000;else if(inc<=3600000)k=inc*0.3+80000;else if(inc<=6600000)k=inc*0.2+440000;else if(inc<=8500000)k=inc*0.1+1100000;else k=1950000;
  const kyuyo=Math.max(0,inc-Math.floor(k));
  const taxable=Math.floor(Math.max(0,kyuyo-si*12-430000)/1000)*1000;
  let sho=taxable*0.10; const adj=taxable<=2000000?Math.min(50000,taxable)*0.05:Math.max(50000-(taxable-2000000),2500)*0.05; sho=Math.max(0,Math.floor((sho-adj)/100)*100);
  const kin=kyuyo>450000?5000:0; // rough non-taxable line (simplified)
  const rtaxYear=sho+kin, rtax=Math.round(rtaxYear/12);
  return {hs,health:health+kodomo,pension,emp,itax,rtax,y1:w-si-itax,y2:w-si-itax-rtax};
}
if(typeof module!=='undefined'){module.exports=calc;}
