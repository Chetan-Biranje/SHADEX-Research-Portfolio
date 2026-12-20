const assert = require('node:assert/strict')
const fs = require('node:fs')
const menu = {value:'All',add(){}}, output = {}
const body = {replaceChildren(){},insertRow(){return {insertCell(){return {}}}}}
const document = {querySelector: key=>({select:menu,tbody:body,output}[key])}
const Option = function(){}
const script = fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
require('node:vm').runInNewContext(script,{document,Option})
for (const [value,expected] of [['Draft',[1,0]],['Pending',[1,1]],['Informational',[1,1]],['All',[5,4]]]) {
 menu.value=value
 menu.onchange()
 assert.equal(output.textContent,expected[0]+' visible • '+expected[1]+' submitted • $0 paid')
}
