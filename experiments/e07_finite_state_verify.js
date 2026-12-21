function run(k){
 const states=[];for(const m of ['S','C','B'])for(let r=0;r<=100;r+=k)for(let f=0;f<=(m==='C'?100:0);f+=k)if((m!=='C'||f>0)&&(m!=='B'||r>0))states.push([m,r,f]);
 const events=['gain','entry_ground','entry_air','finish','tick','hit','intro','liberation','falltone'];
 function next([m,r,f],e){
  if(e==='gain'&&m==='S')r=Math.min(100,r+k);
  if(e==='entry_ground'&&m==='S'&&r===100)return ['C',r,100];
  if(e==='finish'&&m==='C')return ['S',0,0];
  if(e==='tick'&&m==='C')return f<=k?(r===0?['S',0,0]:['B',r,0]):['C',r,f-k];
  if(e==='tick'&&m==='B')return r<=k?['S',0,0]:['B',r-k,0];
  if(['hit','intro','liberation'].includes(e)&&m==='B')m='S';
  if(e==='intro')r=Math.min(100,r+20);
  if(e==='liberation')r=Math.min(100,r+40);
  if(m==='C'&&['hit','intro','liberation','falltone'].includes(e))f=100;
  return [m,r,f];
 }
 const key=s=>s.join(','), valid=new Set(states.map(key)), reached=new Set(['S,0,0']), queue=[['S',0,0]];let violations=0,illegal=0,dead=0,conflicts=0, recovery=0;
 for(const s of states){let change=false;for(const e of events){const t=next(s,e);if(!valid.has(key(t)))violations++;if(s[0]!=='C'&&t[0]==='C'&&!(s[0]==='S'&&s[1]===100&&e==='entry_ground'))illegal++;if(key(t)!==key(s))change=true;}if(!change)dead++;if(s[0]==='B'&&next(s,'hit')[0]==='S')recovery++;if(key(next(next(s,'tick'),'hit'))!==key(next(next(s,'hit'),'tick')))conflicts++;}
 for(let i=0;i<queue.length;i++)for(const e of events){const t=next(queue[i],e);if(!reached.has(key(t))){reached.add(key(t));queue.push(t)}}
 return {k,states:states.length,checks:states.length*events.length,violations,illegal,dead,reached:reached.size,modes:[...new Set(queue.map(s=>s[0]))].join(''),burnout:states.filter(s=>s[0]==='B').length,recovery,conflicts};
}
const results=[5,10,20].map(run);
console.table(results);
