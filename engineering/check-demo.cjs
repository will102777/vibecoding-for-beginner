// Optional browser test from the repo root. Requires playwright-core and Edge.
// 選用瀏覽器測試，在專案根目錄執行，需要 playwright-core 與 Edge。
const {chromium}=require('playwright-core'),{pathToFileURL}=require('url'), assert=require('assert')
;(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true})
try{
for(const width of [390,1280]){
const p=await browser.newPage({viewport:{width,height:860}})
const errors=[]
p.on('pageerror',e=>errors.push(e.message))
await p.goto(pathToFileURL('start.html').href+'#en')
assert.equal(await p.locator('html').getAttribute('lang'),'en')
for(const [action,title] of [['','active requirement'],['continue','did not change'],['back','active requirement'],['hold','stays unchanged'],['back','active requirement'],['approve','Three requested'],['handoff','colors first'],['reset','active requirement']]){
 if(action)await p.click('[data-action='+action+']')
 for(const lang of ['zh-Hant','en']){
 await p.click('button[lang='+lang+']')
 const t=await p.textContent('#title')
 assert(lang==='en'?t.includes(title):/[一-鿿]/.test(t),t)
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&!document.body.innerText.includes('undefined')))
 }
}
assert.deepEqual(errors,[])
console.log(width,'OK')
}
}finally{await browser.close()}
})()
