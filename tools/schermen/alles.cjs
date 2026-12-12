// Maakt de app-schermen voor de website, per taal. gebruik: node alles.cjs <uitmap> [talen] [namen]
const {chromium}=require('playwright');const fs=require('fs');
const TEL={w:375,h:811,s:1.6}, TAB={w:1200,h:833,s:1}, BREED={w:1200,h:628,s:1};
const SCHERMEN=[
 ['ouder-home','m-ouder','/',TEL],['vastzetten','m-ouder','/beheer?tab=tablet',TEL],['taal-ouders','m-ouder','/zinnen',TEL],
 ['opa-home','m-opa','/',TEL],['prikbord','m-ouder','/prikbord',TEL],['kaart-lijst','m-ouder','/uitjes',TAB],
 ['kind-home','m-emma','/kind',TAB],['leren-es','m-emma','/kind/leren',TAB],['games','m-emma','/kind/spelletjes',BREED],
 ['leren-sommen','m-emma','/kind/leren/vak/topografie',TAB],['klusjes','m-emma','/kind/klusjes',TAB],['klusjes-feest','m-emma','/kind/klusjes',TAB,'vroeg'],['bellen-spelen','m-emma','/kind/bellen?gesprek=g1',TAB],
];
const UID={'m-ouder':'u-ouder','m-emma':'u-emma','m-daan':'u-daan','m-opa':'u-opa'};
const b64=o=>Buffer.from(JSON.stringify(o)).toString('base64url');
(async()=>{const [uit,talenArg='nl,en,es,de',namenArg='']=process.argv.slice(2);fs.mkdirSync(uit,{recursive:true});
const b=await chromium.launch();
for(const taal of talenArg.split(',')) for(const [naam,as,pad,v,doe] of SCHERMEN){ if(namenArg && !namenArg.split(',').includes(naam)) continue;
  await fetch('http://localhost:54321/__data');await fetch('http://localhost:54321/__as/'+as);await fetch('http://localhost:54321/__taal/'+taal);
  const uid=UID[as];const tok=b64({alg:'HS256',typ:'JWT'})+'.'+b64({sub:uid,exp:4102444800,role:'authenticated',aud:'authenticated'})+'.x';
  const sess={access_token:tok,refresh_token:'r',token_type:'bearer',expires_in:999999,expires_at:4102444800,user:{id:uid,aud:'authenticated',role:'authenticated',email:'demo@example.invalid',app_metadata:{},user_metadata:{}}};
  const ctx=await b.newContext({viewport:{width:v.w,height:v.h},deviceScaleFactor:v.s,locale:taal,timezoneId:'Europe/Madrid'});
  await ctx.addInitScript(([s,t])=>{if(!sessionStorage.getItem('__init')){sessionStorage.setItem('__init','1');localStorage.setItem('sb-localhost-auth-token',JSON.stringify(s));localStorage.setItem('nestmundo.leestaal.v1',t);localStorage.setItem('kaart.weergave','lijst');}},[sess,taal]);
  await ctx.route(/tile\.openstreetmap\.org/,r=>r.abort());await ctx.route(/video\.nestmundo\.invalid/,r=>r.fulfill({contentType:'text/html',body:fs.readFileSync(__dirname+'/kamer.html','utf8')}));
  const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',naam,taal,e.message.slice(0,150)));
  await p.goto('http://localhost:5199'+pad);await p.waitForTimeout(doe==='vroeg'?1400:(naam==='klusjes'?6000:3500));await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);
  await p.addStyleTag({content:'*{caret-color:transparent!important} .versie,[class*=versie]{display:none!important}'});
  await p.screenshot({path:`${uit}/${naam}-${taal}.png`});await ctx.close();console.log('klaar',naam,taal);}
await b.close()})();
