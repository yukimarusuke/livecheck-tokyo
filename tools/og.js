// Generates docs/assets/og.png (1200x630 share image). Run: node tools/og.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});
await p.setContent(`<html><body style="margin:0;width:1200px;height:630px;background:#141821;color:#fff;font-family:Arial,Helvetica,sans-serif;display:flex;flex-direction:column;justify-content:center;padding:0 80px;box-sizing:border-box">
<div style="font-size:30px;font-weight:700;letter-spacing:2px;color:#9DB0FF">LIVECHECK<span style="color:#fff">.TOKYO</span></div>
<div style="font-size:72px;font-weight:800;line-height:1.08;margin-top:24px">Where in Tokyo can<br>you afford to live?</div>
<div style="font-size:32px;margin-top:30px;color:#D6DAE3">Take-home pay · rent · safety · all 23 wards</div>
<div style="font-size:24px;margin-top:40px;color:#9AA3B5">Built on official Japanese data</div></body></html>`);
await p.screenshot({path:path.join(__dirname,'..','docs','assets','og.png')});await b.close();})();
