// Run with node check-lighthouse.cjs. No dependencies.
const {readFileSync}=require('node:fs')
const assert=require('node:assert/strict')
const source=readFileSync(__dirname+'/lighthouse-visit.html','utf8').split('<script>')[1].split('</script>')[0]
const elements={},handlers={}
function el(){return {children:[],classList:{toggle(){}},append(x){this.children.push(x)},replaceChildren(){this.children=[]},focus(){this.onfocus();document.activeElement=this},click(){this.onclick()},selectedIndex:0,value:'25'}}
const document={getElementById:id=>elements[id]??=el(),createElement:el,addEventListener:(k,v)=>handlers[k]=v}
const ui=Function('document',source+';return {nodes,choices,restart,show,memory,get options(){return options},get current(){return current}}')(document)
const seen=new Set(),edges=new Set()
for(const guns of [25,60])for(const repair of [25,50]){
 const reachable=new Set(['day','night','ruby','buzz','ferry']),escaping=new Set(['out'])
 for(const id of reachable){
  if(id==='out')continue
  seen.add(id)
  const lines=ui.choices(id,{guns,repair})
  assert(lines.length>0&&lines.length<=5,id)
  assert.equal(lines.length,new Set(lines.map(x=>x[0])).size,id)
  for(const [label,to] of lines){
   assert(to==='out'||Object.hasOwn(ui.nodes,to),id+' '+to)
   edges.add(id+' '+label+' '+to)
   reachable.add(to)
  }
 }
 for(let i=0;i<reachable.size;i++)for(const id of reachable)
  if(id!=='out'&&ui.choices(id,{guns,repair}).some(([,to])=>escaping.has(to)))escaping.add(id)
 assert.deepEqual([...reachable].filter(k=>!escaping.has(k)),[])
}
assert.deepEqual(Object.keys(ui.nodes).filter(k=>!seen.has(k)),[])
const key=k=>handlers.keydown({key:k,target:{},preventDefault(){}})
const go=to=>{
 const i=ui.options.findIndex(x=>x[1]===to)
 assert(i>=0,ui.current+' to '+to)
 key(String(i+1))
 assert.equal(ui.current,to)
}
key('ArrowDown')
assert.equal(document.activeElement,elements.list.children[1]);document.activeElement.click()
assert.equal(ui.current,'air')
for(const path of ['air walk away private bye out day','home len identify offer space out ruby rdog','chair blame back gun novice bye out ruby ferry','air signal miss dryer bye out','air signal fix loop done bye out ruby buzz','coffee when sit out ruby rbye','gun scope wink sit out']){
 elements.repair.value=path.includes('fix')?'50':'25'
 elements.guns.value=path.includes('scope')?'60':'25'
 elements.time.selectedIndex=Number(path.startsWith('coffee'))
 ui.restart()
 path.split(' ').forEach(go)
 if(path.endsWith('day'))assert.match(elements.words.textContent,/isn't here/)
}
console.log(seen.size+' scenes, '+edges.size+' static choices across skill settings. Seven interaction paths passed.')
