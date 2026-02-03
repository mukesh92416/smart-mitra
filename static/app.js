async function send(){

 let m = msg.value;

 chat.innerHTML += "<p>You: "+m+"</p>";

 chat.innerHTML += "<p id='load'>Mitra is thinking...</p>";

 let r = await fetch("/chat", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify({msg:m})
 });

 let data = await r.json();

 document.getElementById("load").remove();

 chat.innerHTML += "<p>Mitra: "+data.reply+"</p>";

}
let MODE = "local";

function setMode(m){

 MODE = m;

 document.getElementById("localBtn").classList.remove("active");
 document.getElementById("wikiBtn").classList.remove("active");

 if(m=="local")
    document.getElementById("localBtn").classList.add("active");

 if(m=="wiki")
    document.getElementById("wikiBtn").classList.add("active");

 chat.innerHTML += `<div class='mitra'>Mode changed to: ${m}</div>`;
}function preset(s){

 if(s=="math")
   msg.value = "Solve: ";

 if(s=="physics")
   msg.value = "Explain physics concept: ";

 if(s=="chem")
   msg.value = "Explain chemistry reaction: ";

 setMode('local');   // force local mode
}function enterSend(e){
  if(e.key === "Enter"){
     send();
  }
}let recognition = null;
let isListening = false;

function toggleVoice(){
document.getElementById("freq").style.opacity =
   isListening ? 1 : .2;
  const mic = document.getElementById("micBtn");

  // STOP IF ALREADY LISTENING
  if(isListening){
     recognition.stop();
     isListening = false;
     mic.innerText = "🎤";
     mic.classList.remove("listening");
     return;
  }

  try{

    recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();

    recognition.lang = "en-US";

    recognition.onstart = ()=>{
       isListening = true;
       mic.innerText = "⏹";
       mic.classList.add("listening");
    };

    recognition.onresult = (event)=>{
       document.getElementById("msg").value =
           event.results[0][0].transcript;

       send();
    };

    recognition.onend = ()=>{
       isListening = false;
       mic.innerText = "🎤";
       mic.classList.remove("listening");
    };

    recognition.start();

  }catch(err){
    alert("Browser does not support speech recognition");
  }
}speak(data.reply);let c = document.getElementById("matrix");
let ctx = c.getContext("2d");

c.height = window.innerHeight;
c.width = window.innerWidth;

let letters = "アカサタナハマヤラワ0123456789";
letters = letters.split("");

let font = 14;
let cols = c.width/font;
let drops = [];

for(let x=0;x<cols;x++) drops[x]=1;

function draw(){
 ctx.fillStyle="rgba(0,0,20,.08)";
 ctx.fillRect(0,0,c.width,c.height);

 ctx.fillStyle="#0f0";
 ctx.font=font+"px monospace";

 for(let i=0;i<drops.length;i++){
  let t = letters[Math.floor(Math.random()*letters.length)];
  ctx.fillText(t,i*font,drops[i]*font);

  if(drops[i]*font>c.height && Math.random()>0.975)
     drops[i]=0;

  drops[i]++;
 }
}

setInterval(draw,40);// ===== THEME SYSTEM =====
function setTheme(t){
   document.body.className = t;
   localStorage.setItem("theme", t);
}

// load on start
let savedTheme = localStorage.getItem("theme") || "anime";
setTheme(savedTheme);
document.getElementById("theme").value = savedTheme;