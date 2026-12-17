import streamlit as st
import streamlit.components.v1 as components
import base64

st.set_page_config(
    page_title="Lenda das Cobrinhas | Jardim Celestial",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
  html, body, [data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at 50% 0%, #173b4b 0%, #0b1c2b 52%, #07121f 100%);
  }
  [data-testid="stHeader"], footer, #MainMenu { visibility: hidden; }
  .block-container { max-width: 1180px; padding: 0.35rem 0.7rem 0; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;padding:4px 0 8px">
  <div style="letter-spacing:.32em;text-transform:uppercase;font:11px Georgia,serif;color:#9ed8d3">
    aventura • magia • jardim celestial
  </div>
  <h1 style="margin:5px 0;color:#f4e6bf;font:700 clamp(25px,4vw,38px) Georgia,serif;text-shadow:0 2px 16px #77d9d077">
    A LENDA DAS COBRINHAS
  </h1>
</div>
""", unsafe_allow_html=True)

GAME_HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
  <style>
    * { box-sizing: border-box; }
    html, body { margin: 0; background: transparent; color: #f5ebd4; font-family: Georgia, serif; overflow: hidden; }
    .shell { max-width: 1100px; margin: 0 auto; padding: 7px 8px 10px; }
    .panel {
      border: 1px solid #e8cd8fb8; border-radius: 17px;
      background: linear-gradient(135deg,#1c3d4bf5,#0a1b2bfA 60%,#142e3bf5);
      box-shadow: 0 12px 34px #0008,inset 0 0 28px #8edbd20d;
      padding: 10px;
    }
    .topline { display:flex;align-items:center;justify-content:space-between;padding:3px 17px 10px;color:#b9d8d1;font:10px Arial,sans-serif;letter-spacing:.18em;text-transform:uppercase; }
    .stats { display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:9px; }
    .stat { text-align:center;padding:8px 4px 7px;border:1px solid #bda87575;border-radius:10px;background:linear-gradient(145deg,#264b5b,#10293b); }
    .stat small { display:block;color:#b8d9d4;font:9px Arial,sans-serif;letter-spacing:.13em;margin-bottom:4px; }
    .stat strong { color:#f4dfa9;font:700 clamp(17px,3vw,24px) Georgia,serif; }
    .arena { position:relative;border-radius:12px;border:1px solid #d6bd827a;overflow:hidden;background:#0a1b28; }
    canvas { display:block;width:100%;aspect-ratio:1.48/1;touch-action:none;outline:none; }
    .overlay { position:absolute;inset:0;display:none;align-items:center;justify-content:center;flex-direction:column;text-align:center;padding:18px;background:#07121fe3;backdrop-filter:blur(5px); }
    .overlay h2 { color:#f4dfb0;font-size:clamp(27px,5vw,44px);letter-spacing:.08em;margin:5px; }
    .overlay p { color:#c5e4dc;font:15px Arial,sans-serif;margin:8px 0 17px; }
    .controls { display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:10px; }
    button { border:1px solid #ead59f;color:#f8efd9;border-radius:9px;padding:10px 15px;cursor:pointer;font:bold 12px Arial,sans-serif;letter-spacing:.05em;background:linear-gradient(180deg,#4c7b7e,#244a5a);touch-action:manipulation; }
    button:active { transform:translateY(1px); }
    button.gold { color:#263a3d;background:linear-gradient(180deg,#f5e4b6,#c9a968); }
    .mobile-pad { display:none;justify-content:center;margin:10px auto 0; }
    .pad { display:grid;grid-template-columns:47px 47px 47px;grid-template-rows:43px 43px 43px;gap:4px; }
    .pad button { padding:0;font-size:18px;border-radius:10px; }
    .up{grid-column:2;grid-row:1}.left{grid-column:1;grid-row:2}.down{grid-column:2;grid-row:2}.right{grid-column:3;grid-row:2}
    .hint { text-align:center;color:#a9c9c5;font:10px Arial,sans-serif;line-height:1.7;padding:8px 6px 1px; }
    @media(max-width:700px) {
      .mobile-pad{display:flex}.shell{padding:3px}.panel{padding:7px}.topline{padding-bottom:7px;font-size:8px}
    }
  </style>
</head>
<body>
  <div class="shell">
    <div class="panel">
      <div class="topline"><span>✦ capítulo I · bosque das águas ✦</span><span>✧ EXPEDIÇÃO ✧</span></div>
      <div class="stats">
        <div class="stat"><small>✧ PONTUAÇÃO ✧</small><strong id="score">0</strong></div>
        <div class="stat"><small>✧ FRUTAS ✧</small><strong id="fruitCount">0</strong></div>
        <div class="stat"><small>✧ RITMO ✧</small><strong id="speed">1.0×</strong></div>
      </div>
      <div class="arena">
        <canvas id="scene" aria-label="Jogo das cobrinhas"></canvas>
        <div class="overlay" id="gameOver">
          <div style="font-size:30px;color:#f3d99f">✧ ❖ ✧</div>
          <h2>FIM DE JOGO</h2>
          <p id="finalScore">Você coletou 0 frutas.</p>
          <button class="gold" id="restartOverlay">↻ RECOMEÇAR A JORNADA</button>
        </div>
      </div>
      <div class="controls">
        <button id="colorBtn">✿ MUDAR COR DA COBRA</button>
        <button class="gold" id="restartBtn">↻ NOVA JORNADA</button>
      </div>
      <div class="mobile-pad">
        <div class="pad">
          <button class="up" id="up">▲</button>
          <button class="left" id="left">◀</button>
          <button class="down" id="down">▼</button>
          <button class="right" id="right">▶</button>
        </div>
      </div>
      <div class="hint">DESLIZE O DEDO OU USE AS SETAS NO CELULAR · MOUSE GUIA A COBRINHA<br>TECLADO: SETAS / WASD · A: TROCAR COR · B: REINICIAR</div>
    </div>
  </div>

  <script>
    const canvas = document.getElementById("scene");
    const ctx = canvas.getContext("2d");
    const COLS = 18, ROWS = 14;
    const palette = ["#62d5ae","#70bce9","#e88bb9","#e9bf70","#b59aee","#73d8d8","#e8d77b"];
    let paletteIndex = 0, snakeColor = palette[0];
    let snake, direction, nextDirection, fruit, score, ended, started;
    let lastStep = performance.now(), swipeStart = null, mouseTarget = null;
    let stars = [];
    const character = new Image();
    character.src = "__CHARACTER_DATA_URI__";

    for (let i = 0; i < 55; i++) {
      stars.push({x:Math.random(),y:Math.random(),r:.4+Math.random()*1.3,a:.15+Math.random()*.55});
    }

    function resize() {
      const rect = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(rect.width * dpr);
      canvas.height = Math.round(rect.height * dpr);
      ctx.setTransform(dpr,0,0,dpr,0,0);
    }
    new ResizeObserver(resize).observe(canvas);

    function placeFruit() {
      let p;
      do {
        p = {x:Math.floor(Math.random()*COLS),y:Math.floor(Math.random()*ROWS)};
      } while (snake.some(s => s.x === p.x && s.y === p.y));
      fruit = p;
    }

    function reset() {
      snake = [{x:4,y:7},{x:3,y:7},{x:2,y:7}];
      direction = {x:1,y:0};
      nextDirection = {x:1,y:0};
      score = 0;
      ended = false;
      started = false;
      mouseTarget = null;
      placeFruit();
      document.getElementById("gameOver").style.display = "none";
      updateHud();
      lastStep = performance.now();
    }

    function updateHud() {
      const interval = getInterval();
      document.getElementById("score").textContent = score;
      document.getElementById("fruitCount").textContent = score;
      document.getElementById("speed").textContent = (215/interval).toFixed(1)+"×";
    }

    function getInterval() {
      return Math.max(78,215-(snake.length-3)*4.2);
    }

    function setDirection(x,y) {
      if (ended) return;
      started = true;
      if (x === -direction.x && y === -direction.y) return;
      if (x === -nextDirection.x && y === -nextDirection.y) return;
      nextDirection = {x,y};
    }

    function finish() {
      ended = true;
      document.getElementById("finalScore").textContent = `Você coletou ${score} ${score===1?"fruta":"frutas"} nesta jornada.`;
      document.getElementById("gameOver").style.display = "flex";
    }

    function step() {
      if (ended) return;
      if (mouseTarget) {
        const h = snake[0], dx = mouseTarget.x-h.x, dy = mouseTarget.y-h.y;
        if (Math.abs(dx) >= 1 || Math.abs(dy) >= 1) {
          const candidates = Math.abs(dx)>=Math.abs(dy)
            ? [{x:Math.sign(dx),y:0},{x:0,y:Math.sign(dy)}]
            : [{x:0,y:Math.sign(dy)},{x:Math.sign(dx),y:0}];
          for (const d of candidates) {
            if (!(d.x===-direction.x && d.y===-direction.y)) { setDirection(d.x,d.y); break; }
          }
        }
      }
      direction = {...nextDirection};
      const head = {x:snake[0].x+direction.x,y:snake[0].y+direction.y};
      if (head.x<0 || head.x>=COLS || head.y<0 || head.y>=ROWS) { finish(); return; }
      const ate = head.x===fruit.x && head.y===fruit.y;
      const body = ate ? snake : snake.slice(0,-1);
      if (body.some(p=>p.x===head.x&&p.y===head.y)) { finish(); return; }
      snake.unshift(head);
      if (ate) { score++; placeFruit(); updateHud(); } else snake.pop();
    }

    window.addEventListener("keydown",e=>{
      const k=e.key.toLowerCase();
      if(["arrowup","arrowdown","arrowleft","arrowright"," "].includes(k)) e.preventDefault();
      if(k==="b"){reset();return}
      if(k==="a"){changeColor();return}
      if(k==="arrowup"||k==="w")setDirection(0,-1);
      if(k==="arrowdown"||k==="s")setDirection(0,1);
      if(k==="arrowleft")setDirection(-1,0);
      if(k==="arrowright"||k==="d")setDirection(1,0);
    });

    canvas.addEventListener("pointermove",e=>{
      if(e.pointerType!=="mouse"||ended)return;
      const r=canvas.getBoundingClientRect();
      const gw=r.width/COLS,gh=r.height/ROWS;
      mouseTarget={x:Math.floor((e.clientX-r.left)/gw),y:Math.floor((e.clientY-r.top)/gh)};
    });
    canvas.addEventListener("pointerdown",e=>{if(e.pointerType==="touch")swipeStart={x:e.clientX,y:e.clientY}});
    canvas.addEventListener("pointerup",e=>{
      if(e.pointerType!=="touch"||!swipeStart)return;
      const dx=e.clientX-swipeStart.x,dy=e.clientY-swipeStart.y;swipeStart=null;
      if(Math.max(Math.abs(dx),Math.abs(dy))<16)return;
      if(Math.abs(dx)>Math.abs(dy))setDirection(dx>0?1:-1,0);else setDirection(0,dy>0?1:-1);
    });

    function bind(id,x,y){document.getElementById(id).addEventListener("pointerdown",e=>{e.preventDefault();setDirection(x,y)})}
    bind("up",0,-1);bind("down",0,1);bind("left",-1,0);bind("right",1,0);
    function changeColor(){paletteIndex=(paletteIndex+1)%palette.length;snakeColor=palette[paletteIndex]}
    document.getElementById("colorBtn").addEventListener("click",changeColor);
    document.getElementById("restartBtn").addEventListener("click",reset);
    document.getElementById("restartOverlay").addEventListener("click",reset);

    function draw(now) {
      const w=canvas.clientWidth,h=canvas.clientHeight;
      const cw=w/COLS,ch=h/ROWS;
      ctx.clearRect(0,0,w,h);
      const bg=ctx.createLinearGradient(0,0,w,h);
      bg.addColorStop(0,"#173b4b");bg.addColorStop(1,"#0a1b28");
      ctx.fillStyle=bg;ctx.fillRect(0,0,w,h);
      ctx.save();
      ctx.globalAlpha=.38;
      for(const s of stars){ctx.fillStyle=`rgba(180,232,220,${s.a})`;ctx.beginPath();ctx.arc(s.x*w,s.y*h,s.r,0,Math.PI*2);ctx.fill()}
      ctx.restore();

      for(let y=0;y<ROWS;y++){
        for(let x=0;x<COLS;x++){
          ctx.fillStyle=(x+y)%2?"#244657":"#1b394a";
          ctx.fillRect(x*cw+1,y*ch+1,cw-2,ch-2);
        }
      }

      ctx.strokeStyle="#d6bd8270";ctx.lineWidth=3;
      ctx.strokeRect(cw*.5,ch*.5,w-cw,h-ch);

      const fx=(fruit.x+.5)*cw,fy=(fruit.y+.5)*ch;
      ctx.save();
      ctx.translate(fx,fy+Math.sin(now*.005)*2);
      ctx.shadowColor="#ff6379";ctx.shadowBlur=16;
      ctx.fillStyle="#ff6379";ctx.beginPath();ctx.arc(0,2,Math.min(cw,ch)*.28,0,Math.PI*2);ctx.fill();
      ctx.fillStyle="#75c985";ctx.beginPath();ctx.ellipse(5,-Math.min(cw,ch)*.29,5,10,-.5,0,Math.PI*2);ctx.fill();
      ctx.restore();

      snake.forEach((p,i)=>{
        const x=(p.x+.5)*cw,y=(p.y+.5)*ch;
        const radius=Math.min(cw,ch)*(i===0?.38:.34);
        ctx.save();
        if(i===0){
          const spriteSize=Math.min(cw,ch)*1.7;
          ctx.translate(x,y);
          ctx.rotate(Math.atan2(direction.y,direction.x)-Math.PI/2);
          if(character.complete){
            ctx.drawImage(character,-spriteSize/2,-spriteSize/2,spriteSize,spriteSize);
          }else{
            ctx.fillStyle=snakeColor;
            ctx.beginPath();ctx.arc(0,0,radius,0,Math.PI*2);ctx.fill();
          }
        }else{
          ctx.shadowColor=snakeColor;ctx.shadowBlur=5;
          ctx.fillStyle=snakeColor;
          ctx.beginPath();ctx.arc(x,y,radius,0,Math.PI*2);ctx.fill();
          ctx.shadowBlur=0;
          ctx.strokeStyle="rgba(255,255,255,.22)";ctx.lineWidth=2;ctx.stroke();
        }
        ctx.restore();
      });
    }

    function animate(now) {
      if(started&&!ended&&now-lastStep>=getInterval()){step();lastStep=now}
      draw(now);
      requestAnimationFrame(animate);
    }

    resize();reset();requestAnimationFrame(animate);
  </script>
</body>
</html>"""

with open("/root/assets/paimon.png", "rb") as character_file:
    character_base64 = base64.b64encode(character_file.read()).decode("ascii")

GAME_HTML = GAME_HTML.replace(
    "__CHARACTER_DATA_URI__",
    "data:image/png;base64," + character_base64,
)

components.html(GAME_HTML, height=940, scrolling=False)

st.markdown("""
<div style="text-align:center;color:#91bcb7;font:10px Georgia,serif;letter-spacing:.13em;padding:0 0 8px">
UMA PEQUENA AVENTURA EM UM JARDIM ENCANTADO
</div>
""", unsafe_allow_html=True)
