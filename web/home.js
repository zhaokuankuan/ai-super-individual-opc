'use strict'
const edition=document.documentElement.dataset.edition||'full'
const $ = id => document.getElementById(id)
const routes = {
  零基础入门:[22,47,59], 电商接单:[16,18,22], 办公提效:[71,72,73],
  内容创作:[33,43,47], 编程实践:[85,87,88], 自动化服务:[91,92,93]
}
const keys = ['group','tool','level','formats']
for (const key of keys) {
  for (const value of new Set(projects.flatMap(x=>x[key]))) $(key).add(new Option(value,value))
}
for (const name of Object.keys(routes)) $('route').add(new Option(name,name))
const nav = document.querySelector('nav')
const state = {star:[],done:[],recent:[]}
const drafts = new Map()
const key = 'opc.learning.v1'
let current
function unavailable(){ $('storage').textContent=' 当前环境无法保存学习记录。' }
try {
  const saved = JSON.parse(localStorage.getItem(key))
  for(const k in state) if(Array.isArray(saved?.[k])) state[k]=saved[k].filter(n=>projects.some(x=>x.n===n))
} catch { unavailable() }
function persist(){
  try { localStorage.setItem(key,JSON.stringify(state)) } catch { unavailable() }
}
function show(x){
  current=x
  const n=x.n
  $('msg').textContent=''
  document.querySelector('h1').textContent=x.name
  $('tag').textContent=[n,x.group,x.level,x.tool].join('　/　')
  $('types').textContent='练习文件　'+x.formats.join(' · ')
  for(const id of ['brief','task','guide','detail','check','sell']) $(id).textContent=x[id]
  $('detail').textContent=[x.detail,'试做　'+x.practice,'返修　'+x.repair].filter(Boolean).join('\n')
  $('need').textContent='收件　'+x.need
  $('qa').textContent='约定交付　'+x.output+'。复核　'+x.qa+'。'
  for(const id of ['prompt','review']) $(id).value=(drafts.get(n)||x)[id]
  $('preview').href=document.querySelector('img').src='delivery/previews/'+n+'.jpg'
  $('links').replaceChildren()
  const links={
    '项目教程':'projects/'+n+'.md','样稿工作台':'lab/index.html#'+n,
    '四步实操':'runs/index.html#'+n,'主文件':'delivery/'+n+'/'+x.primary,
    '下载 Skill':'skills/opc-'+n+'.zip','内部制作包':'delivery/packages/'+n+'.zip',
    '客户交付':'delivery/client.html#'+n,'经营台账':'business/index.html#'+n
  }
  for(const [name,url] of Object.entries(links)){
    if(edition!=='full'&&url.startsWith('delivery/packages/'))continue
    if(edition==='learn'&&(url.startsWith('runs/')||name==='主文件'||name==='样稿工作台'))continue
    const a=document.createElement('a')
    a.textContent=name
    a.href=url
    if(url.endsWith('.zip')) a.download=''
    else a.target='_blank'
    a.rel='noopener'
    $('links').append(a)
  }
  document.querySelector('details').open=false
  for(const [id,label,active] of [['star','☆ 收藏','★ 已收藏'],['done','完成练习','✓ 已完成']]){
    const on=state[id].includes(n)
    $(id).textContent=on?active:label
    $(id).setAttribute('aria-pressed',String(on))
  }
  for(const b of nav.children) b.classList.toggle('active',b.value===n)
  const button=nav.querySelector('.active')
  if(button){
    const y=button.getBoundingClientRect().top-nav.getBoundingClientRect().top
    if(y<0||y+button.offsetHeight>nav.clientHeight)nav.scrollTop+=y
  }
}
function visit(x){
  state.recent=[x.n,...state.recent.filter(n=>n!==x.n)].slice(0,20)
  persist()
  show(x)
  location.replace('#'+x.n)
  if($('view').selectedIndex===2) list(x.n)
}
function list(prefer=current?.n){
  const terms=$('q').value.toLowerCase().trim().split(/\s+/)
  const route=routes[$('route').value]
  const view=$('view').selectedIndex
  const items=projects.filter(x=>{
    const fields=[x.n,x.name,x.group,x.brief,x.task,x.tool,x.need,x.output,...x.formats].join(' ').toLowerCase()
    return terms.every(t=>fields.includes(t)) &&
      keys.every(k=>!$(k).value||[x[k]].flat().includes($(k).value)) &&
      (!route||route.includes(+x.n)) &&
      [true,state.star.includes(x.n),state.recent.includes(x.n),state.done.includes(x.n),!state.done.includes(x.n)][view]
  })
  if(view===2) items.sort((a,b)=>state.recent.indexOf(a.n)-state.recent.indexOf(b.n))
  else if(route) items.sort((a,b)=>route.indexOf(+a.n)-route.indexOf(+b.n))
  $('count').textContent=items.length+' 项'
  $('progress').textContent='已完成 '+state.done.length+' / '+projects.length
  nav.replaceChildren()
  $('project').hidden=!items.length
  if(!items.length){ nav.textContent='没有匹配的项目，请调整筛选条件。';return }
  for(const x of items){
    const b=document.createElement('button')
    b.value=x.n
    b.textContent=x.n+'　'+x.name+(state.star.includes(x.n)?' ★':'')+(state.done.includes(x.n)?' ✓':'')
    b.onclick=()=>visit(x)
    nav.append(b)
  }
  show(items.find(x=>x.n===prefer)||items[0])
}
for(const id of ['q',...keys,'route','view']) $(id).oninput=()=>list()
$('clear').onclick=()=>{
  for(const id of ['q',...keys,'route','view']) $(id).value=''
  list()
}
for(const id of ['star','done']) $(id).onclick=()=>{
  const n=current.n
  state[id]=state[id].includes(n)?state[id].filter(v=>v!==n):[...state[id],n]
  persist()
  list()
}
for(const id of ['prompt','review']) $(id).oninput=()=>{
  const draft={prompt:$('prompt').value,review:$('review').value}
  if(draft.prompt===current.prompt&&draft.review===current.review) drafts.delete(current.n)
  else drafts.set(current.n,draft)
  $('msg').textContent=drafts.has(current.n)?'已暂存至本页关闭或刷新':''
}
window.onbeforeunload=e=>{if(drafts.size){e.preventDefault();e.returnValue=true}}
$('reset').onclick=()=>{
  if(drafts.has(current.n)&&!confirm('放弃本项的制作和返修编辑？'))return
  drafts.delete(current.n)
  show(current)
}
$('copy').onclick=async()=>{
  $('prompt').select()
  try{await navigator.clipboard.writeText($('prompt').value);$('msg').textContent='已复制'}
  catch{$('msg').textContent='已选中，请手动复制'}
}
list(location.hash.slice(1))
visit(current)
