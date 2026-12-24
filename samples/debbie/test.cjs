const fs=require('fs'),assert=require('assert'),vm=require('vm')
const elem=()=>({children:[],append(...args){this.children.push(...args)},replaceChildren(){this.children=[]}})
const dom={},document={createElement:elem,getElementById(id){return dom[id]??=elem()}}
const js=fs.readFileSync('The Blue Coat.html','utf8').split('<script>')[1].split('</script>')[0]
vm.runInNewContext(js+`
for(const k in bank)for(let i=0;i<100;i++){
 let s=fresh(),seen=[]
 for(let j=0;j<40;j++){let t=visit(s,k);if(!t)continue;assert(!seen.slice(-Math.min(6,bank[k].length-1)).includes(t));seen.push(t)}
 assert(seen.length>=6 && seen.length<=10)
}
`,{document,assert})
dom.options.children[1].onclick();dom.options.children[1].onclick();dom.options.children[0].onclick();assert(dom.result.textContent.includes('-5'));dom.back.onclick();dom.reset.onclick();assert.equal(dom.options.children.length,3);dom.forty.onclick();console.log('PASS choices, back, reset, 400 runs of 40 encounters')
