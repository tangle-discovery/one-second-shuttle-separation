const fs=require('fs'), crypto=require('crypto'),zlib=require('zlib')
const read=p=>fs.readFileSync(p,'utf8'),hash=p=>crypto.createHash('sha256').update(read(p)).digest('hex')
let tags=[], sets=['','../stations/planes/source/'].map(base=>{
 let tag=hash(base+'parameters.json');tags.push(tag)
 let data={};for(let name of ['parameters','paths','scaled','instant','gapband']){
   let x=JSON.parse(read(base+name+'.json'))
   if(name!=='parameters'&&x.hash!==tag)throw Error('different inputs '+name)
   data[name]=x
 }
 if(base){data.compare=JSON.parse(read(base+"compare.json"));if(data.compare.hash!==tag)throw Error("different family study")}
 if(!base){data.edges=JSON.parse(read('edges.json'));if(data.edges.hash!==tag)throw Error('stale sections')}
 return data
})
let payload=zlib.gzipSync(JSON.stringify(sets),{level:9}).toString('base64')
let js=require('esbuild').buildSync({entryPoints:['view.js'],bundle:true,write:false,minify:true,define:{DATASET:JSON.stringify(payload)}}).outputFiles[0].text
let licenses=[read(require.resolve('three').split('/build/')[0]+'/LICENSE'),read(require.resolve('fflate').split('/lib/')[0]+'/LICENSE')].join('\n')
const page=read('page.html').replace('HASH','Drawing stations · '+tags[1]+'<br>First estimate · '+tags[0]).replace('CODE',()=>js).replace('</html>','<!--'+licenses+'-->\n</html>')
if(Buffer.byteLength(page)>7*1024*1024)throw Error('page too big')
fs.writeFileSync('../index.html',page)
