const fs=require('fs'),{Story}=require('inkjs'),assert=require('assert')
let count=0,ends=new Set()
function walk(path=[]){
 const s=new Story(fs.readFileSync('story.json','utf8').replace(/^\uFEFF/,''))
 let lines=[]
 function read(){while(s.canContinue)lines.push(s.Continue().trim())}
 read()
 for(const i of path){lines=[];s.ChooseChoiceIndex(i);read()}
 assert(lines.length && path.length<8)
 const options=s.currentChoices.map(c=>[c.text,walk([...path,c.index])])
 if(!options.length){ends.add(lines.at(-1));count++}
 return {lines,options,caps:s.variablesState.caps}
}
const tree=walk()
console.log(count,ends.size,tree.options.map(o=>o[0]))
assert.equal(ends.size,5)
fs.writeFileSync('The Blue Coat.html',fs.readFileSync('page','utf8').replace('TREE_DATA',JSON.stringify(tree)))
