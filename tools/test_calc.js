// Run: node tools/test_calc.js  (official worked examples and premium-table rows)
const a=require('assert'),calc=require('../docs/assets/calc.js'),W=calc.withhold;
// NTA denshi_01.pdf (2027+): pay after social insurance, spouse + dependants
a.equal(W(177000,2027,2),110); a.equal(W(446000,2027,8),770); a.equal(W(775200,2027,3),58790);
// Kyokai Kenpo Tokyo R8 table, 260,000 and 240,000 grades (employee half incl. child support levy)
let r=calc(250000,{year:2026}); a.deepEqual([r.hs,r.health,r.pension,r.emp,r.itax,r.y1],[260000,13104,23790,1250,4760,207096]);
r=calc(250000,{year:2026,age40:true}); a.equal(r.care+r.health,14911+299);
r=calc(240000,{year:2026,age40:true}); a.equal(r.care+r.health,13764+276);
r=calc(250000,{year:2027}); a.deepEqual([r.itax,r.y1],[4590,207266]);
// FY2027 resident tax: higher minimum deduction only matters for low pay
a.equal(calc(250000,{year:2026}).rtax,calc(250000,{year:2027}).rtax);
a.ok(calc(150000,{year:2027}).rtax<calc(150000,{year:2026}).rtax);
console.log('calc ok');
