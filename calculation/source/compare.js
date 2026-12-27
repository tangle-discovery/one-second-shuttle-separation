import {sets} from './datasets.js'
export function compareFamilies(key,id,side,st,scaled){
 const data=sets[1].compare,code=String(st)+Number(scaled)
 const m=data.rows[code+id],hits=data.contacts[code+side]
 const cm=v=>(v/10).toFixed(1).replace('-','−')
 const rows=['Recorded','Aft sealed','Aft burns'].map((title,i)=>{
  const [n,lo,mid,hi]=m[i][key]
  return '<tr><td>'+title+'</td><td>'+n.toLocaleString('en-US')+'</td><td>'+cm(mid)+'<br><small>'+cm(lo)+' to '+cm(hi)+'</small></td></tr>'
 }).join('')
 return '<div class="familycheck"><h2>Do the two cuts change the answer?</h2><p>'+id+' silent at '+(key/20).toFixed(2)+' s. Count how often it alone leaves least room in 2,000 trials. Compare the median gap lost and the middle 95% in centimetres.</p>'+
 '<table><thead><tr><th>Timing</th><th>Least room</th><th>Loss in cm</th></tr></thead><tbody>'+rows+'</tbody></table>'+
 '<p>In a separate check, losing all four '+(side==='R'?'right':'left')+' nose motors gave <b>'+hits[0]+'</b> contacts in 5,000 trials with the recorded timing, <b>'+hits[1]+'</b> with the aft face sealed and <b>'+hits[2]+'</b> with it burning.</p>'+
 '<p>The motion on screen uses the recorded force. In these extra runs, each of 100 pressure fits shifted when the push came. The measured total and the push up to the main burn’s end stayed fixed. This tests timing alone.</p></div>'
}
