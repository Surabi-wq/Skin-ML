const TAU = Math.PI * 2;
const rand = (a,b) => a + Math.random() * (b-a);
const clamp = (v,a,b) => Math.max(a,Math.min(b,v));

export class VFXEngine {
  constructor(canvas, onStats = () => {}) {
    this.canvas = canvas;
    this.ctx = canvas.getContext("2d", { alpha: true, desynchronized: true });
    this.onStats = onStats;
    this.width = 1; this.height = 1; this.dpr = 1;
    this.particles = []; this.rings = []; this.ribbons = []; this.bursts = []; this.chains = []; this.waves = [];
    this.skill = "ultimate"; this.elapsed = 0; this.last = 0; this.fps = 0;
    this.quality = "balanced"; this.reduced = false; this.running = false;
    this.pointer = {x:.5,y:.54}; this.frame = 0;
    this.resizeObserver = new ResizeObserver(() => this.resize());
    this.resizeObserver.observe(canvas.parentElement);
    this.resize();
    this.loop = this.loop.bind(this);
  }
  resize() {
    const rect = this.canvas.getBoundingClientRect();
    this.width = Math.max(1, rect.width); this.height = Math.max(1, rect.height);
    this.dpr = Math.min(window.devicePixelRatio || 1, this.quality === "high" ? 1.6 : 1.15);
    this.canvas.width = Math.round(this.width*this.dpr);
    this.canvas.height = Math.round(this.height*this.dpr);
    this.ctx.setTransform(this.dpr,0,0,this.dpr,0,0);
  }
  setQuality(value) { this.quality=value; this.resize(); }
  setReduced(value) { this.reduced=value; }
  start() { if(!this.running){this.running=true;requestAnimationFrame(this.loop);} }
  stop() { this.running=false; }
  clear() { this.particles.length=0;this.rings.length=0;this.ribbons.length=0;this.bursts.length=0;this.chains.length=0;this.waves.length=0; }
  trigger(skill=this.skill, x=.5, y=.54) {
    this.skill=skill;this.pointer={x:clamp(x,0,1),y:clamp(y,0,1)};
    const px=this.width*this.pointer.x, py=this.height*this.pointer.y;
    const scale=this.quality==="low"?.62:this.quality==="high"?1.25:1;
    const reduced=this.reduced;
    const addRing=(radius,speed,life,width=3,kind="gold")=>this.rings.push({x:px,y:py,r:radius,speed,life,max:life,w:width,kind,rotation:rand(0,TAU)});
    const addBurst=(count,speed,life,kind="cyan",spread=TAU)=>{
      const total=Math.max(5,Math.round(count*scale*(reduced?.48:1)));
      for(let i=0;i<total;i++){const angle=rand(-spread/2,spread/2)-Math.PI/2;const velocity=rand(speed*.45,speed);
        this.particles.push({x:px,y:py,vx:Math.cos(angle)*velocity,vy:Math.sin(angle)*velocity,life:rand(life*.55,life),max:life,size:rand(1.2,kind==="gold"?3.2:2.5),kind,drag:.965});}
    };
    if(skill==="basic"){
      addRing(8,180, .42,3,"cyan");addBurst(25,190,.5,"gold",1.3);addBurst(18,110,.38,"cyan",1.8);
      this.ribbons.push({x:px,y:py,angle:-.65,life:.36,max:.36,length:Math.min(this.width*.42,190),kind:"slash"});
      this.bursts.push({x:px,y:py,life:.3,max:.3,r:8});
    } else if(skill==="one"){
      addRing(12,210,.72,4,"gold");addRing(30,155,.9,2,"cyan");addBurst(48,150,.75,"cyan");addBurst(28,95,.85,"gold");
      this.waves.push({x:px,y:py,r:8,life:.8,max:.8});
      this.bursts.push({x:px,y:py,life:.65,max:.65,r:12});
    } else if(skill==="two"){
      addRing(16,115,.9,3,"cyan");addBurst(30,115,.8,"gold");
      for(let i=0;i<(reduced?2:4);i++)this.ribbons.push({x:px,y:py,angle:i*TAU/4,life:.95,max:.95,length:rand(70,125),kind:"ribbon",phase:rand(0,TAU)});
      this.bursts.push({x:px,y:py,life:.65,max:.65,r:10});
    } else {
      addRing(5,170,1.5,5,"gold");addRing(24,140,1.8,3,"cyan");addRing(48,105,2,2,"gold");
      addBurst(75,175,1.5,"cyan");addBurst(55,125,1.7,"gold");
      for(let i=0;i<(reduced?3:7);i++)this.ribbons.push({x:px,y:py,angle:i*TAU/7,life:1.8,max:1.8,length:rand(90,165),kind:"ribbon",phase:rand(0,TAU)});
      for(let i=0;i<6;i++)this.chains.push({x:px,y:py,angle:i*TAU/6,life:1.55,max:1.55,length:rand(90,145),phase:rand(0,TAU)});
      this.waves.push({x:px,y:py,r:5,life:1.25,max:1.25});
      this.bursts.push({x:px,y:py,life:1.25,max:1.25,r:15});
    }
    const cap=this.quality==="low"?115:this.quality==="high"?360:230;
    if(this.particles.length>cap)this.particles.splice(0,this.particles.length-cap);
    this.elapsed=0;
  }
  loop(now) {
    if(!this.running)return;
    const dt=this.last?Math.min((now-this.last)/1000,.04):.016;this.last=now;this.elapsed+=dt;this.frame++;
    this.update(dt);this.draw();
    if(this.frame%12===0)this.onStats({particles:this.particles.length,fps:Math.round(1/Math.max(dt,.001))});
    requestAnimationFrame(this.loop);
  }
  update(dt) {
    const motionScale=this.reduced?.58:1;
    dt*=motionScale;
    for(const p of this.particles){p.x+=p.vx*dt;p.y+=p.vy*dt;p.vx*=p.drag;p.vy=p.vy*p.drag+14*dt;p.life-=dt;}
    this.particles=this.particles.filter(p=>p.life>0);
    for(const r of this.rings){r.r+=r.speed*dt;r.life-=dt;r.rotation+=dt*.55;}
    this.rings=this.rings.filter(r=>r.life>0);
    for(const r of this.ribbons)r.life-=dt;
    this.ribbons=this.ribbons.filter(r=>r.life>0);
    for(const r of this.chains)r.life-=dt;
    this.chains=this.chains.filter(r=>r.life>0);
    for(const w of this.waves){w.r+=260*dt;w.life-=dt;}
    this.waves=this.waves.filter(w=>w.life>0);
    for(const b of this.bursts){b.life-=dt;b.r+=150*dt;}
    this.bursts=this.bursts.filter(b=>b.life>0);
  }
  draw() {
    const c=this.ctx,w=this.width,h=this.height;c.clearRect(0,0,w,h);
    const cx=w*this.pointer.x,cy=h*this.pointer.y;
    const glow=c.createRadialGradient(cx,cy,2,cx,cy,Math.min(w,h)*.43);
    glow.addColorStop(0,"rgba(24,132,220,.13)");glow.addColorStop(1,"rgba(5,16,30,0)");
    c.fillStyle=glow;c.fillRect(0,0,w,h);
    // Faint arena geometry
    c.save();c.translate(cx,cy);c.strokeStyle="rgba(104,176,220,.10)";c.lineWidth=1;
    c.beginPath();c.arc(0,0,Math.min(w,h)*.29,0,TAU);c.stroke();
    c.setLineDash([3,9]);c.beginPath();c.arc(0,0,Math.min(w,h)*.38,0,TAU);c.stroke();c.setLineDash([]);c.restore();
    for(const r of this.rings)this.drawRing(r);
    for(const w of this.waves)this.drawWave(w);
    for(const r of this.ribbons)this.drawRibbon(r);
    for(const r of this.chains)this.drawChain(r);
    for(const b of this.bursts)this.drawBurst(b);
    for(const p of this.particles)this.drawParticle(p);
    // Core sigil
    c.save();c.translate(cx,cy);c.globalAlpha=.55;c.strokeStyle="#e8c16e";c.lineWidth=1.2;
    c.beginPath();c.moveTo(0,-12);c.lineTo(8,0);c.lineTo(0,12);c.lineTo(-8,0);c.closePath();c.stroke();
    c.fillStyle="#70eaff";c.shadowColor="#29baff";c.shadowBlur=15;c.beginPath();c.arc(0,0,3,0,TAU);c.fill();c.restore();
  }
  drawRing(r) {
    const c=this.ctx,a=clamp(r.life/r.max,0,1),gold=r.kind==="gold";
    c.save();c.translate(r.x,r.y);c.rotate(r.rotation);c.globalAlpha=Math.min(1,a*1.5);
    c.strokeStyle=gold?"#f0c66e":"#48dfff";c.lineWidth=r.w;c.shadowColor=c.strokeStyle;c.shadowBlur=this.quality==="low"?4:12;
    c.beginPath();c.arc(0,0,r.r,0,TAU*.84);c.stroke();
    c.lineWidth=1;c.globalAlpha*=.65;c.setLineDash([5,7]);c.beginPath();c.arc(0,0,r.r*.82,0,TAU);c.stroke();c.setLineDash([]);
    // Batik-inspired diamond ticks
    const count=this.quality==="low"?12:22;
    for(let i=0;i<count;i++){const a=i*TAU/count,rr=r.r*.96;c.save();c.rotate(a);c.translate(rr,0);c.rotate(Math.PI/4);c.strokeRect(-2,-2,4,4);c.restore();}
    c.restore();
  }
  drawRibbon(r) {
    const c=this.ctx,life=clamp(r.life/r.max,0,1),phase=(r.max-r.life)*5+(r.phase||0);
    c.save();c.translate(r.x,r.y);c.rotate(r.angle);c.globalAlpha=life*.9;
    if(r.kind==="slash"){
      const g=c.createLinearGradient(-r.length*.5,0,r.length*.5,0);g.addColorStop(0,"rgba(35,150,255,0)");g.addColorStop(.5,"#d8f8ff");g.addColorStop(1,"rgba(238,190,100,0)");
      c.strokeStyle=g;c.lineWidth=13;c.shadowColor="#31bfff";c.shadowBlur=18;c.beginPath();c.moveTo(-r.length*.5,0);c.quadraticCurveTo(0,-22,r.length*.5,0);c.stroke();
      c.strokeStyle="#e9c16e";c.lineWidth=2;c.stroke();c.restore();return;
    }
    c.strokeStyle="#40d8ff";c.lineWidth=this.quality==="low"?5:8;c.shadowColor="#178dff";c.shadowBlur=14;
    c.beginPath();for(let i=0;i<=30;i++){const t=i/30,rad=16+t*r.length,ang=phase+t*2.8;const x=Math.cos(ang)*rad,y=Math.sin(ang)*rad*.38;if(i===0)c.moveTo(x,y);else c.lineTo(x,y);}c.stroke();
    c.strokeStyle="#efc66e";c.lineWidth=2;c.shadowBlur=5;c.beginPath();for(let i=0;i<=24;i++){const t=i/24,rad=22+t*r.length*.88,ang=phase+t*2.8+.18;const x=Math.cos(ang)*rad,y=Math.sin(ang)*rad*.38;if(i===0)c.moveTo(x,y);else c.lineTo(x,y);}c.stroke();
    c.restore();
  }

  drawWave(w) {
    const c=this.ctx,a=clamp(w.life/w.max,0,1);
    c.save();c.translate(w.x,w.y);c.globalAlpha=a*.8;
    c.strokeStyle="#55dcff";c.lineWidth=5;c.shadowColor="#238fff";c.shadowBlur=14;
    c.beginPath();c.ellipse(0,0,w.r,w.r*.34,0,0,TAU);c.stroke();
    c.strokeStyle="#edc46e";c.lineWidth=1.5;c.beginPath();c.ellipse(0,0,w.r*.88,w.r*.29,0,0,TAU);c.stroke();
    c.restore();
  }
  drawChain(r) {
    const c=this.ctx,a=clamp(r.life/r.max,0,1);
    c.save();c.translate(r.x,r.y);c.rotate(r.angle);c.globalAlpha=a*.9;
    const segments=this.quality==="low"?7:12;
    c.strokeStyle="#e9c16e";c.lineWidth=2;c.shadowColor="#3bcfff";c.shadowBlur=this.quality==="low"?3:9;
    c.beginPath();
    for(let i=0;i<=segments;i++){
      const t=i/segments,rad=22+t*r.length,offset=Math.sin(t*8+(r.max-r.life)*5+(r.phase||0))*9;
      const x=rad,y=offset;
      if(i===0)c.moveTo(x,y);else c.lineTo(x,y);
      if(i>0&&i%2===0){c.moveTo(x-4,y-4);c.lineTo(x+4,y+4);}
    }
    c.stroke();
    for(let i=0;i<=segments;i+=2){const t=i/segments,rad=22+t*r.length,offset=Math.sin(t*8+(r.max-r.life)*5+(r.phase||0))*9;c.beginPath();c.arc(rad,offset,2.5,0,TAU);c.stroke();}
    c.restore();
  }
  drawBurst(b) {
    const c=this.ctx,a=clamp(b.life/b.max,0,1);c.save();c.translate(b.x,b.y);c.globalAlpha=a;
    c.strokeStyle="#eac36e";c.lineWidth=2;c.shadowColor="#42cfff";c.shadowBlur=18;
    for(let i=0;i<8;i++){c.rotate(TAU/8);c.beginPath();c.moveTo(0,b.r*.35);c.lineTo(0,b.r);c.stroke();c.beginPath();c.moveTo(-5,b.r*.72);c.lineTo(0,b.r*.82);c.lineTo(5,b.r*.72);c.stroke();}
    c.restore();
  }
  drawParticle(p) {
    const c=this.ctx,a=clamp(p.life/p.max,0,1),gold=p.kind==="gold";
    c.save();c.globalAlpha=a;c.fillStyle=gold?"#f2c96f":"#6eeaff";c.shadowColor=gold?"#e6a83d":"#20aaff";c.shadowBlur=this.quality==="low"?3:9;
    c.beginPath();c.arc(p.x,p.y,p.size*a+.25,0,TAU);c.fill();c.restore();
  }
  destroy(){this.stop();this.resizeObserver.disconnect();}
}