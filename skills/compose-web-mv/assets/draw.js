// Coordinates 1600 × 900. Absolute audio time, with no previous-frame state.
function draw(c,{t,q,u,since}){
 const {sin,cos,PI}=Math, smooth=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
 const aqua='#58eedc',blue='#599aff',ivory='#ffe5ba';
 function lamp(x,y,r,col,a){
   const g=c.createRadialGradient(x,y,0,x,y,r);
   g.addColorStop(0,col);g.addColorStop(1,col+'00');
   c.fillStyle=g;c.globalAlpha=a;c.fillRect(x-r,y-r,2*r,2*r)
 }
 function thread(fn,col,w,a){
   c.globalAlpha=a;c.strokeStyle=col;c.lineWidth=w;c.beginPath();
   for(let k=0;k<=192;k++){const [x,y]=fn(k/192);c.lineTo(x,y)}c.stroke()
 }
 c.globalCompositeOperation='lighter';lamp(800,420,860,'#083365',.7);
 for(let i=0;i<380;i++){
   const x=(i*523.57+9*t)%1600,y=(i*327.54+16*cos(t+i)+900)%900;
   lamp(x,y,1.8+3*(i%7===0),blue,.28+.2*sin(t+i))
 }
 if(q.id==='draw-in'){
   let p=smooth(since('pull')/3);
   for(let j=-24;j<=24;j++){
     const ray=v=>[1600*v,395+(.24+.76*(1-p*sin(PI*v)))*(j*10+125*sin(7*v+t+.047*j)*sin(PI*v))];
     thread(ray,j%4?blue:aqua,1.6,.38);
     lamp(...ray((j%2?.99:.01)+(.49*p+.04*sin(t+j))*(j%2?-1:1)),13,aqua,.75)
   }
   lamp(800,395,86,ivory,.77*p)
 }else if(q.id==='cross'){
   const dt=since('meet'),rise=smooth(dt/2);
   for(const side of [-1,1]){
     const col=side>0?aqua:ivory;
     for(let j=0;j<33;j++){
       const ray=v=>{let a=Math.min(0,dt-v*1.19);return [800+side*330*a,395+side*128*sin(a*3.3)*(-a/2)+v*(j-16)*4]};
       thread(ray,col,1,.22*(1-rise));
       if(j===0)lamp(...ray(0),80,col,1-rise)
     }
   }
   if(dt>=0){
     lamp(800,395,365,ivory,Math.exp(-3*dt));
     for(let i=0;i<46;i++){
       const radius=(1-Math.exp(-1.4*dt))*(160+i*14);
       thread(v=>[800+radius*cos(2*PI*v),395+radius*.32*sin(2*PI*v)+12*sin(17*v+t+i*.23)],i%8?blue:ivory,1.8,.56-.39*rise)
     }
   }
 }else if(q.id==='write'){
   let p=smooth(since('echo')/2.6);
   for(let j=0;j<50;j++){
     const fn=v=>{let a=PI*2*v,r=165+14*j;
       return [800+(1-p)*r*cos(a)+p*(v-.5)*1660,395+(1-p)*r*.32*sin(a)+p*(4*(j-25)+110*sin(10*v+j*.032-t*2))]};
     thread(fn,j%6?aqua:ivory,1.3,.27);lamp(...fn((u+j*.017)%1),10,ivory,.54)
   }
 }
}
