import { VFXEngine } from "./effects.js";

const canvas=document.querySelector("#vfx");
const count=document.querySelector("#particle-count");
const fps=document.querySelector("#fps-readout");
const effectName=document.querySelector("#effect-name");
const hint=document.querySelector("#stage-hint");
const quality=document.querySelector("#quality");
const motion=document.querySelector("#motion");
const names={
 basic:"BASIC ATTACK · PUKULAN ENERGI",
 one:"SKILL 1 · GELOMBANG BATIK",
 two:"SKILL 2 · SELENDANG SAMUDRA",
 ultimate:"ULTIMATE · PUSARAN NUSANTARA"
};
let selected="ultimate";
const engine=new VFXEngine(canvas,stats=>{
 count.textContent="PARTIKEL: "+stats.particles;
 fps.textContent="FPS: "+stats.fps;
});
engine.start();

function selectSkill(skill,trigger=true){
 selected=skill;
 document.querySelectorAll(".skill-btn").forEach(btn=>{
  const active=btn.dataset.skill===skill;
  btn.classList.toggle("active",active);
  btn.setAttribute("aria-pressed",String(active));
 });
 effectName.textContent=names[skill];
 hint.textContent="KETUK ARENA UNTUK MEMICU "+skill.toUpperCase();
 if(trigger)engine.trigger(skill);
}
document.querySelectorAll(".skill-btn").forEach(btn=>btn.addEventListener("click",()=>selectSkill(btn.dataset.skill)));
quality.addEventListener("change",()=>engine.setQuality(quality.value));
motion.addEventListener("change",()=>engine.setReduced(motion.checked));
document.querySelector("#replay").addEventListener("click",()=>engine.trigger(selected));

function pointerPosition(event){
 const rect=canvas.getBoundingClientRect();
 return {x:(event.clientX-rect.left)/rect.width,y:(event.clientY-rect.top)/rect.height};
}
canvas.addEventListener("pointerdown",event=>{
 const p=pointerPosition(event);engine.trigger(selected,p.x,p.y);
 hint.textContent="EFEK DIPICU · "+names[selected];
});
window.addEventListener("keydown",event=>{
 if(event.target instanceof HTMLInputElement||event.target instanceof HTMLSelectElement)return;
 const map={"1":"basic","2":"one","3":"two","4":"ultimate"};
 if(map[event.key])selectSkill(map[event.key]);
});
document.addEventListener("visibilitychange",()=>{
 if(document.hidden)engine.stop();else engine.start();
});
window.addEventListener("beforeunload",()=>engine.destroy());
selectSkill("ultimate");

// Register the offline app shell when served from HTTPS or localhost.
if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("./service-worker.js").catch(error => {
      console.warn("Sarung Atlas offline support could not be enabled:", error);
    });
  }, { once: true });
}
