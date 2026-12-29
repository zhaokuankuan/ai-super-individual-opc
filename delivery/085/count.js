document.querySelector('textarea').oninput=e=>{
 const s=e.target.value;document.querySelector('p').textContent='含空白 '+[...s].length+'　去空白 '+[...s.replace(/\s/g,'')].length
}