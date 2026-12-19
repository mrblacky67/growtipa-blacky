// Evaluate Anderson's pinned stride with our own heel marks, in doorway units.
// Only the six math helpers and stride are evaluated. No network or browser.
import { readFileSync, writeFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { runInNewContext } from 'node:vm'
import { resolve } from 'node:path'
const kit=process.argv[2]||process.env.ANDERSON_ROOT || 'anderson-animation'
const read=n=>readFileSync(resolve(kit,'engine',n),'utf8').replaceAll('\r\n','\n')
const walk=read('footwork.js')
const sha=createHash('sha1').update('blob '+Buffer.byteLength(walk)+'\0').update(walk).digest('hex')
if(sha!=='ae657c7f74faa26036c443b60db7e14da373d838') throw Error('Expected the reviewed footwork.js revision')
const math=read('props.js').split('export const frac')[0].replaceAll('export const','const')
const code=walk.slice(walk.indexOf('function stride('),walk.indexOf('export function overpass'))
const stride=runInNewContext(math+'\nconst shino=[];\n'+code+'\nstride',{}, {timeout:750})
const marks=[[3,53],[9,91],[15,127],[21,163],[28,197],[35,230],[43,263],[50,297],[57,332],[64,369],[71,406],[78,442],[86,476]]
const poses={}
for(let f=22;f<72;f++){
 const q=stride(marks,f,3.5*36/300,true)
 const planted=marks.findLast(p=>p[0]<=f)[1]
 if(!q.step.feet.some(([dx,lift])=>lift===0 && Math.abs(q.x+3.5*dx-planted)<1e-6))throw Error('Plant slipped at '+f)
 poses[f]=q
}
writeFileSync('Study/stride.json', JSON.stringify({marks,poses},null,1))
console.log('Verified sole contact in',Object.keys(poses).length,'exposures')
