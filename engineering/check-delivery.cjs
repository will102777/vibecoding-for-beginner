// Synthetic approvals only. Isolated example / 僅在暫存副本模擬核可
const {chromium}=require('playwright-core')
const fs=require('node:fs'),path=require('node:path'),os=require('node:os')
const {pathToFileURL}=require('node:url'),assert=require('node:assert/strict')
const root=path.resolve(__dirname,'../skills/vibecoding-for-beginner')
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'vg-check-'))
const write=(name,data)=>fs.writeFileSync(path.join(dir,name),data)
const doc=labels=>'<meta charset=utf-8><style>button{background:#2358a4;color:white}</style>'+labels.map(t=>'<button onclick="document.querySelector(\'output\').textContent=this.textContent">'+t+'</button>').join('')+'<output></output>'
const run=(tool,...args)=>JSON.parse(require('node:child_process').execFileSync('python',['-B',path.join(root,'scripts',tool+'.py'),...args],{cwd:dir,encoding:'utf8'}))
const memory=(...args)=>run('vibecore',...args)
const workflow=(...args)=>run('workflow',...args)
;(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true})
 try{
 for(const lang of ['zh-Hant','en']){
 const en=lang==='en', labels=en?['Add','Search','Settings']:['新增','搜尋','設定']
 const asset=name=>path.join(root,'assets',name+(en?'.en':'')+'.json')
 const fresh=id=>lang+id+'.json'
 const file=lang+'.html', draft='draft'+file, png=lang+'.png'
 const opts=['--target',file,'--preview',png]
 const a=[asset('home'),'--key','buttons','--new',labels.join(' / ')]
 const change=memory('review',...a)
 memory('apply',...a,'--confirm',change.token,'--out',fresh('state'))
 const s=fresh('state')
 assert.equal(workflow('next',s).next,'decide')
 const p=await browser.newPage()
 const open=f=>p.goto(pathToFileURL(path.join(dir,f)).href)
 write(file,doc(labels.slice(0,1)))
 const baseline=lang+'-base.html'
 fs.copyFileSync(path.join(dir,file),path.join(dir,baseline))
 await open(file)
 await p.click('button')
 assert.equal(await p.textContent('output'),labels[0])
 write(draft,doc(labels))
 await open(draft)
 await p.screenshot({path:path.join(dir,png)})
 const spec=JSON.parse(fs.readFileSync(asset('change'),'utf8'))
 spec.recovery=baseline
 write(fresh('spec'),JSON.stringify(spec))
 const ticket=workflow('plan',s,'--spec',fresh('spec'),...opts,'--out',fresh('ticket'))
 workflow('authorize',s,'--ticket',fresh('ticket'),'--confirm',ticket.digest,...opts,'--out',fresh('approved'))
 fs.copyFileSync(path.join(dir,draft),path.join(dir,file))
 const buildArgs=[s,'--approval',fresh('approved'),...opts]
 const {revision}=workflow('build',...buildArgs)
 await open(file)
 const buttons=p.locator('button')
 assert.equal(await buttons.count(),3)
 for(let i=0;i<3;i++){
 await buttons.nth(i).click()
 assert.equal(await p.textContent('output'),labels[i])
 }
 const styles=await buttons.evaluateAll(bs=>bs.map(b=>[getComputedStyle(b).backgroundColor,getComputedStyle(b).color]))
 for(const [bg,fg] of styles){assert.equal(bg,'rgb(35, 88, 164)');assert.equal(fg,'rgb(255, 255, 255)')}
 await buttons.first().click()
 assert.equal(await p.textContent('output'),labels[0])
 const results={}
 for(const [id,observed] of Object.entries({buttons:labels.join(' / '),color:styles[0][0],contrast:styles[0][1],regression:labels[0]}))
 results[id]={passed:true,observed,proof:'check-delivery.cjs / '+id}
 write(fresh('proof'),JSON.stringify({revision,tester:'Edge / synthetic fixture',results}))
 workflow('finish',...buildArgs,'--evidence',fresh('proof'),'--out',fresh('closed'))
 assert.equal(workflow('next',fresh('closed')).next,'stop')
 assert.equal(memory('focus',fresh('closed'),'--key','buttons').current.items.buttons.version,2)
 console.log(lang,'decide -> stop',labels,styles[0])
 await p.close()
 }
 }finally{await browser.close()}
})()
