'use strict'
const $=id=>document.getElementById(id)
const stages=['询价','已报价','已确认','制作中','返修','已交付','已验收','已归档','已取消']
const estimate={hours:'预计工时',rate:'目标时薪',tools:'工具与素材',reserve:'返修预留'}
const actual={price:'约定价',received:'净实收',spent:'实际支出',worked:'实际工时'}
const requirements={use:'用途与渠道',scope:'交付范围',criteria:'验收条件',terms:'修改约定',rights:'授权与交接'}
const numeric=Object.keys({...estimate,...actual})
const fields=['project','order','alias','stage','date','version','follow',...numeric,...Object.keys(requirements)]
const records=new Map()
let active='',dirty=false,unbacked=false
const find=n=>projects.find(x=>x.n===n)
for(const x of projects) $('project').add(new Option(x.n+'　'+x.name,x.n))
$('filter').add(new Option('全部阶段',''))
for(const s of stages){
  $('stage').add(new Option(s,s))
  $('filter').add(new Option(s,s))
}
for(const [group,labels] of Object.entries({estimate,actual,requirements})){
  for(const [id,label] of Object.entries(labels)){
    const wrap=document.createElement('label')
    wrap.textContent=label
    const el=document.createElement(group==='requirements'?'textarea':'input')
    el.id=id
    if(group==='requirements'){el.rows=2;el.maxLength=4000}
    else{el.inputMode='decimal';el.maxLength=10;el.value='0';el.required=true}
    wrap.append(el)
    $(group).append(wrap)
  }
}
// 金额按分，工时按百分之一小时。工时成本仅在相乘后舍入一次。
function units(value){
  if(!/^\d{1,7}(\.\d{1,2})?$/.test(value)) throw Error('金额与工时须非负，最多七位整数、两位小数')
  const [whole,part='']=value.split('.')
  return BigInt(whole)*100n+BigInt(part.padEnd(2,'0'))
}
function money(v){
  const n=v<0n?-v:v
  return (v<0n?'-':'')+n/100n+'.'+String(n%100n).padStart(2,'0')
}
function calculate(x){
  const labor=k=>(units(x[k])*units(x.rate)+50n)/100n
  const cash=units(x.received)-units(x.spent)
  return {quote:labor('hours')+units(x.tools)+units(x.reserve),received:units(x.received),
    spent:units(x.spent),cash,net:cash-labor('worked'),due:units(x.price)-units(x.received)}
}
const read=()=>Object.fromEntries(fields.map(k=>[k,$(k).value.trim()]))
function update(){
  try{
    const c=calculate(read())
    $('suggestion').textContent='建议报价　¥ '+money(c.quote)
    $('balance').textContent='约定价减实收 '+money(c.due)+'　现金结余 '+money(c.cash)+'　扣人工结余 '+money(c.net)
    $('apply').disabled=c.quote>999999999n
  }catch(e){
    $('suggestion').textContent=e.message
    $('balance').textContent=''
    $('apply').disabled=true
  }
  $('draft').disabled=!active||dirty
  $('handoff').href='../delivery/client.html#'+$('project').value
}
function render(){
  const all=[...records.values()].map(log=>log.at(-1))
  const prev=$('customer').value
  $('customer').replaceChildren(new Option('全部客户',''))
  const clients=new Set(all.map(x=>x.alias))
  for(const name of clients) $('customer').add(new Option(name,name))
  if(clients.has(prev)) $('customer').value=prev
  const q=$('search').value.trim().toLowerCase()
  const list=all.filter(x=>(!$('filter').value||x.stage===$('filter').value)&&
    (!$('customer').value||x.alias===$('customer').value)&&
    [x.order,x.alias,x.project,find(x.project).name].join(' ').toLowerCase().includes(q))
  $('totals').textContent='筛选内 '+list.length+' 单 · '+new Set(list.map(x=>x.alias)).size+' 位客户'
  $('summary').replaceChildren()
  for(const [k,label] of Object.entries({received:'实收',spent:'支出',cash:'现金结余',net:'扣人工结余'})){
    const card=document.createElement('div'),num=document.createElement('strong')
    card.textContent=label
    num.textContent='¥ '+money(list.reduce((s,x)=>s+calculate(x)[k],0n))
    card.append(num)
    $('summary').append(card)
  }
  const nav=document.querySelector('nav')
  nav.replaceChildren()
  for(const x of list.reverse()){
    const b=document.createElement('button')
    b.textContent=x.order+' · '+x.alias+'\n'+x.stage+'　'+(x.date||'交期待定')+(x.follow?'\n回访 '+x.follow:'')
    b.classList.toggle('active',x.order===active)
    b.onclick=()=>openOrder(x.order)
    nav.append(b)
  }
  if(!list.length)nav.textContent='暂无匹配订单'
}
function defaults(n){
  const x=find(n)||projects[0]
  $('project').value=x.n
  $('scope').value=x.output
  $('criteria').value=x.qa
}
function openOrder(id,force=false){
  if(!force&&dirty&&!confirm('放弃当前表单的未保存修改？'))return
  active=id
  const log=records.get(id)||[]
  $('editor').reset()
  defaults(location.hash.slice(1))
  for(const k of numeric) $(k).value='0'
  if(id)for(const k of fields) $(k).value=log.at(-1)[k]
  $('order').readOnly=!!id
  $('project').disabled=!!id
  $('title').textContent=id?'编辑 '+id:'新建订单'
  $('history').replaceChildren()
  for(const x of [...log].reverse()){
    const li=document.createElement('li')
    li.textContent=[new Date(x.time).toLocaleString(),x.version,x.stage,x.alias,'约定 '+x.price,'实收 '+x.received,'支出 '+x.spent,x.note].join('　')
    $('history').append(li)
  }
  dirty=false
  $('status').textContent=unbacked?'有记录待备份':''
  update()
  render()
}
function valid(x){
  if(!find(x.project)||!stages.includes(x.stage)||!x.order||!x.alias||!x.version||
     !Number.isFinite(Date.parse(x.time))||[...fields,'note','time'].some(k=>typeof x[k]!=='string'||
       x[k].length>($(k)?.maxLength>0?$(k).maxLength:100)))throw Error('订单字段不完整或格式错误')
  for(const k of ['date','follow'])if(x[k]&&(!/^\d{4}-\d\d-\d\d$/.test(x[k])||
    new Date(x[k]).toISOString().slice(0,10)!==x[k]))throw Error('日期无效')
  numeric.forEach(k=>units(x[k]))
}
function change(){
  dirty=true
  $('status').textContent='表单未保存'
  update()
}
$('editor').oninput=change
$('project').onchange=()=>{defaults($('project').value);change()}
$('apply').onclick=()=>{$('price').value=money(calculate(read()).quote);change()}
$('editor').onsubmit=e=>{
  e.preventDefault()
  try{
    const x={...read(),time:new Date().toISOString(),note:$('note').value.trim()}
    valid(x)
    if(!active&&records.has(x.order)) throw Error('订单号已存在，请从列表打开')
    if(!active) records.set(x.order,[])
    records.get(x.order).push(x)
    unbacked=true
    $('filter').value=$('customer').value=$('search').value=''
    openOrder(x.order,true)
  }catch(err){$('status').textContent=err.message}
}
$('new').onclick=()=>openOrder('')
for(const id of ['filter','customer','search']) $(id).oninput=render
function download(name,data){
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}))
  a.download=name+'.internal.json'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),5000)
}
$('draft').onclick=()=>{
  const x=records.get(active).at(-1)
  const fields=Object.fromEntries(['order','version','date',...Object.keys(requirements)].map(k=>[k,x[k]]))
  download('订单',{type:'opc-order-v1',project:x.project,fields})
}
$('backup').onclick=()=>{
  if(dirty){$('status').textContent='请先保存订单';return}
  download('经营台账',{type:'opc-ledger-v1',orders:[...records.values()]})
  unbacked=false
  $('status').textContent='已请求下载，请确认文件保存成功'
}
$('restore').onclick=()=>$('file').click()
$('file').onchange=async e=>{
  const file=e.target.files[0]
  e.target.value=''
  if(!file)return
  try{
    if(file.size>20971520)throw Error('文件超过 20 MiB')
    const data=JSON.parse(await file.text())
    if(data.type!=='opc-ledger-v1'||!Array.isArray(data.orders))throw Error()
    const next=new Map()
    for(const log of data.orders){
      if(!Array.isArray(log)||!log.length||next.has(log[0].order))throw Error()
      for(const x of log){
        valid(x)
        if(x.order!==log[0].order||x.project!==log[0].project)throw Error()
      }
      next.set(log[0].order,log)
    }
    if(!confirm('用备份中的 '+next.size+' 单替换本页全部记录和未保存修改？'))return
    records.clear()
    next.forEach((v,k)=>records.set(k,v))
    unbacked=false
    $('filter').value=$('customer').value=$('search').value=''
    openOrder([...records.keys()][0]||'',true)
  }catch{$('status').textContent='导入失败，检查备份内容和大小（上限 20 MiB）'}
}
window.onbeforeunload=e=>{if(dirty||unbacked){e.preventDefault();e.returnValue=true}}
openOrder('')
