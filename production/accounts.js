const $=s=>document.querySelector(s)
const mode=document.body.dataset.mode
const header={57:'日期,类别,收入,支出',67:'日期,金额',73:'明细编号,数量,单价',95:'地区,项目,截止日,原链'}[mode]
function valid(d){
  return /^\d{4}-\d\d-\d\d$/.test(d)&&Number.isFinite(Date.parse(d))&&new Date(d).toISOString().slice(0,10)===d
}
function cents(s){
  if(!/^-?\d+(\.\d{1,2})?$/.test(s))throw Error('金额应为数字，最多两位小数')
  const [y,f='']=s.replace('-','').split('.')
  return BigInt(y+f.padEnd(2,'0'))*(s.startsWith('-')?-1n:1n)
}
function amount(x){
  const v=x<0n?-x:x
  return (x<0n?'-':'')+v/100n+'.'+String(v%100n).padStart(2,'0')
}
function parse(line){
  const fields=[]
  let pos=0
  while(pos<=line.length){
    const m=/^(?:"((?:[^"]|"")*)"|([^",]*))(,|$)/.exec(line.slice(pos))
    if(!m)throw Error('引号不匹配')
    fields.push((m[1]??m[2]).trim().replaceAll('""','"'))
    pos+=m[0].length
    if(!m[3])break
  }
  return fields
}
function run(){
  const errors=[],out=[],groups=new Map(),bad=new Set()
  let count=0,total=0n
  const field=id=>document.getElementById(id)?.value.trim()
  const today=field('date'),area=field('area'),term=field('term')
  if(mode==='95'&&(!valid(today)||!area||!term)){
    $('pre').textContent='请填写筛选地区、关键词和有效基准日'
    $('#save').disabled=true
    return
  }
  $('textarea').value.split(/\r?\n/).forEach((line,k)=>{
    if(!line.trim())return
    let key
    try{
      const fields=parse(line)
      if(!count&&fields.join(',')===header)return
      count++
      key=fields[0]
      if(fields.length!==header.split(',').length)throw Error('列数不符')
      const [a,b,c,d]=fields
      if(mode==='95'){
        const reason=a!==area||!b.includes(term)?'地区或关键词不符':!valid(c)?'日期待查':c<today?'已过期':c===today?'今日截止，人工核时':'保留，'+area+'且含'+term
        out.push([reason,a,b,c,/^https?:\/\/[^\s]+$/.test(d)?d:'缺有效原链，暂不转发'].join('　'))
      }else if(mode==='73'){
        if(!a||!/^[1-9]\d*$/.test(b)||cents(c)<0n)throw Error('需编号、正整数数量和非负单价')
        const value=cents(c),old=groups.get(a)
        if(!old)groups.set(a,{qty:b,price:value,lines:[k+1]})
        else{
          old.lines.push(k+1)
          if(old.qty!==b||old.price!==value)bad.add(a)
        }
      }else{
        if(!valid(a))throw Error('日期缺失或无效')
        if(mode==='57'){
          if(!b||cents(c)<0n||cents(d)<0n)throw Error('请核对类别或负数')
          const month=a.slice(0,7),v=groups.get(month)||[0n,0n]
          v[0]+=cents(c);v[1]+=cents(d);groups.set(month,v)
        }else{
          const dt=new Date(a)
          dt.setUTCDate(dt.getUTCDate()-(dt.getUTCDay()+6)%7)
          const week=dt.toISOString().slice(0,10)
          groups.set(week,(groups.get(week)||0n)+cents(b))
        }
      }
    }catch(e){
      if(mode==='73'&&key)bad.add(key)
      errors.push('第 '+(k+1)+' 行待核　'+e.message)
    }
  })
  for(const k of [...groups.keys()].sort()){
    const v=groups.get(k)
    if(mode==='57')out.push(k+'　收入 '+amount(v[0])+'　支出 '+amount(v[1])+'　结余 '+amount(v[0]-v[1]))
    if(mode==='67')out.push('周一 '+k+'　'+amount(v)+' 元')
    if(mode==='73'){
      if(bad.has(k)){errors.push('冲突或无效编号 '+k+'　已排除，关联有效格式行 '+v.lines.join('、'));continue}
      const fee=BigInt(v.qty)*v.price
      total+=fee
      out.push(k+'　'+amount(fee)+' 元　保留第 '+v.lines[0]+' 行　排除重复 '+(v.lines.length-1)+' 条')
    }
  }
  if(mode==='73')out.push('合计 '+amount(total)+' 元')
  if(mode==='95')out.unshift('基准日 '+today+'　'+area+'　'+term)
  $('#save').disabled=!count&&!errors.length
  $('pre').textContent=$('#save').disabled?'请输入明细':[...out,...errors].join('\n')
}
$('#upload').onchange=async e=>{
  const file=e.target.files[0]
  if(!file)return
  $('textarea').value=''
  run()
  try{
    $('textarea').value=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer())
    run()
  }catch{$('pre').textContent='文件读取失败，请使用 UTF-8 CSV'}
}
$('button').onclick=run
document.oninput=run
$('#save').onclick=()=>{
  run()
  if($('#save').disabled)return
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([$('pre').textContent],{type:'text/plain;charset=utf-8'}))
  a.download=document.title+'.txt';a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
run()
