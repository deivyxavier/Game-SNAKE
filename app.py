import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Lenda das Cobrinhas | Jardim Celestial",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      html, body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at 50% 0%, #173b4b 0%, #0b1c2b 52%, #07121f 100%);
      }
      [data-testid="stHeader"], footer, #MainMenu { visibility: hidden; }
      .block-container { max-width: 1180px; padding: 0.35rem 0.7rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style="text-align:center;padding:4px 0 8px">
      <div style="letter-spacing:.32em;text-transform:uppercase;font:11px Georgia,serif;color:#9ed8d3">
        aventura • magia • jardim celestial
      </div>
      <h1 style="margin:5px 0;color:#f4e6bf;font:700 clamp(25px,4vw,38px) Georgia,serif;text-shadow:0 2px 16px #77d9d077">
        A LENDA DAS COBRINHAS
      </h1>
    </div>
    """,
    unsafe_allow_html=True,
)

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
      position: relative; border: 1px solid #e8cd8fb8; border-radius: 17px;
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
      <div class="hint">DESLIZE O DEDO OU USE AS SETAS NO CELULAR · MOUSE APONTANDO NA PISTA<br>TECLADO: SETAS / WASD · A: TROCAR COR · B: REINICIAR</div>
    </div>
  </div>

  <script type="module">
    import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";

    const canvas = document.getElementById("scene");
    const COLS = 18, ROWS = 14, CELL = 1;
    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({canvas, antialias:true, alpha:false});
    } catch (error) {
      document.querySelector(".arena").innerHTML = "<div style='padding:40px;text-align:center'>Não foi possível iniciar o WebGL.</div>";
      throw error;
    }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.6));
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.outputColorSpace = THREE.SRGBColorSpace;

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x0b2231);
    scene.fog = new THREE.Fog(0x0b2231,24,48);
    const camera = new THREE.PerspectiveCamera(42,1,0.1,100);
    camera.position.set(0,16,14);
    camera.lookAt(0,0,0);

    scene.add(new THREE.HemisphereLight(0xc9f3ef,0x172638,1.8));
    const key = new THREE.DirectionalLight(0xffe6b5,2.4);
    key.position.set(-8,17,10);
    key.castShadow = true;
    scene.add(key);

    const floor = new THREE.Mesh(new THREE.PlaneGeometry(24,20),new THREE.MeshStandardMaterial({color:0x102b3a,roughness:.8}));
    floor.rotation.x = -Math.PI/2;
    floor.position.y = -.18;
    floor.receiveShadow = true;
    scene.add(floor);

    const tileA = new THREE.MeshStandardMaterial({color:0x254657,roughness:.75});
    const tileB = new THREE.MeshStandardMaterial({color:0x1b394a,roughness:.75});
    const tileGeo = new THREE.BoxGeometry(.96,.22,.96);
    for(let z=0;z<ROWS;z++) for(let x=0;x<COLS;x++){
      const tile = new THREE.Mesh(tileGeo,(x+z)%2?tileA:tileB);
      tile.position.set((x-(COLS-1)/2)*CELL,-.04,(z-(ROWS-1)/2)*CELL);
      tile.receiveShadow = true;
      scene.add(tile);
    }

    function rail(x,z,sx,sz){
      const mesh = new THREE.Mesh(new THREE.BoxGeometry(sx,.2,sz),new THREE.MeshStandardMaterial({color:0x284b58,metalness:.5,roughness:.4}));
      mesh.position.set(x,.02,z); mesh.castShadow=true; scene.add(mesh);
    }
    rail(0,-7.55,19.1,.18); rail(0,7.55,19.1,.18); rail(-9.55,0,.18,15.2); rail(9.55,0,.18,15.2);

    const palette=[0x62d5ae,0x70bce9,0xe88bb9,0xe9bf70,0xb59aee,0x73d8d8,0xe8d77b];
    let paletteIndex=0;
    const snakeMat=new THREE.MeshPhysicalMaterial({color:palette[0],roughness:.25,metalness:.16,clearcoat:.85});
    const bodyGeo=new THREE.SphereGeometry(.53,24,18);
    const head=new THREE.Mesh(new THREE.SphereGeometry(.58,32,24),snakeMat);
    head.scale.set(1.03,.80,1); head.castShadow=true; scene.add(head);

    const eyeMat=new THREE.MeshStandardMaterial({color:0xfff7e8});
    const pupilMat=new THREE.MeshStandardMaterial({color:0x142433});
    for(const x of [-.205,.205]){
      const eye=new THREE.Mesh(new THREE.SphereGeometry(.105,16,12),eyeMat);
      eye.position.set(x,.105,.43); head.add(eye);
      const pupil=new THREE.Mesh(new THREE.SphereGeometry(.052,14,10),pupilMat);
      pupil.position.set(x+.012,.105,.515); head.add(pupil);
    }

    const bowMat=new THREE.MeshPhysicalMaterial({color:0xf28fbd,roughness:.22,clearcoat:1});
    for(const side of [-1,1]){
      const bow=new THREE.Mesh(new THREE.SphereGeometry(.18,20,14),bowMat);
      bow.scale.set(1.35,.55,1.2); bow.position.set(side*.25,.43,-.12); bow.castShadow=true; head.add(bow);
    }
    const bowKnot=new THREE.Mesh(new THREE.SphereGeometry(.09,16,12),new THREE.MeshStandardMaterial({color:0xffdce9}));
    bowKnot.position.set(0,.43,-.12); head.add(bowKnot);

    const bodyMeshes=[];
    function syncBodies(){
      while(bodyMeshes.length<snake.length-1){
        const mesh=new THREE.Mesh(bodyGeo,snakeMat); mesh.scale.set(1,.78,1); mesh.castShadow=true; scene.add(mesh); bodyMeshes.push(mesh);
      }
      while(bodyMeshes.length>snake.length-1) scene.remove(bodyMeshes.pop());
    }

    let fruitGroup=null,fruitLight=null,fruitData=null;
    function makeFruit(){
      let p;
      do{p={x:Math.floor(Math.random()*COLS),z:Math.floor(Math.random()*ROWS)}}while(snake.some(s=>s.x===p.x&&s.z===p.z));
      const colors=[0xff6379,0xffb04d,0xf4dc62,0xb795ff,0x67dce2,0xf28fbd];
      const color=colors[Math.floor(Math.random()*colors.length)];
      fruitData={...p,color};
      if(fruitGroup)scene.remove(fruitGroup);
      if(fruitLight)scene.remove(fruitLight);
      fruitGroup=new THREE.Group();
      const fruit=new THREE.Mesh(new THREE.IcosahedronGeometry(.37,0),new THREE.MeshPhysicalMaterial({color,emissive:color,emissiveIntensity:.22,roughness:.2,clearcoat:1}));
      fruit.castShadow=true; fruitGroup.add(fruit);
      const stem=new THREE.Mesh(new THREE.CylinderGeometry(.035,.045,.20,8),new THREE.MeshStandardMaterial({color:0x815b3a}));
      stem.position.y=.34; fruitGroup.add(stem);
      const wx=(p.x-(COLS-1)/2)*CELL,wz=(p.z-(ROWS-1)/2)*CELL;
      fruitGroup.position.set(wx,.72,wz); scene.add(fruitGroup);
      fruitLight=new THREE.PointLight(color,3.2,3.5); fruitLight.position.set(wx,1,wz); scene.add(fruitLight);
    }

    let snake=[],previousSnake=[],direction={x:1,z:0},nextDirection={x:1,z:0};
    let score=0,ended=false,lastTick=performance.now(),mouseTarget=null,swipeStart=null;
    function world(p){return{x:(p.x-(COLS-1)/2)*CELL,z:(p.z-(ROWS-1)/2)*CELL}}
    function interval(){return Math.max(78,215-(snake.length-3)*4.2)}
    function hud(){
      document.getElementById("score").textContent=score;
      document.getElementById("fruitCount").textContent=score;
      document.getElementById("speed").textContent=(215/interval()).toFixed(1)+"×";
    }
    function setDirection(x,z){
      if(ended)return;
      if(x===-direction.x&&z===-direction.z)return;
      if(x===-nextDirection.x&&z===-nextDirection.z)return;
      nextDirection={x,z};
    }
    function reset(){
      snake=[{x:4,z:7},{x:3,z:7},{x:2,z:7}];
      previousSnake=snake.map(p=>({...p}));
      direction={x:1,z:0};nextDirection={x:1,z:0};score=0;ended=false;mouseTarget=null;
      document.getElementById("gameOver").style.display="none";
      syncBodies();makeFruit();hud();lastTick=performance.now();
    }
    function finish(){
      ended=true;
      document.getElementById("finalScore").textContent=`Você coletou ${score} ${score===1?"fruta":"frutas"} nesta jornada.`;
      document.getElementById("gameOver").style.display="flex";
    }
    function steerMouse(){
      if(!mouseTarget||ended)return;
      const h=snake[0],dx=mouseTarget.x-h.x,dz=mouseTarget.z-h.z;
      if(Math.abs(dx)<1&&Math.abs(dz)<1)return;
      const candidates=Math.abs(dx)>=Math.abs(dz)?[{x:Math.sign(dx),z:0},{x:0,z:Math.sign(dz)}]:[{x:0,z:Math.sign(dz)},{x:Math.sign(dx),z:0}];
      for(const d of candidates){
        if(!(d.x===-direction.x&&d.z===-direction.z)){setDirection(d.x,d.z);break}
      }
    }
    function step(){
      if(ended)return;
      steerMouse();direction={...nextDirection};
      const headPos={x:snake[0].x+direction.x,z:snake[0].z+direction.z};
      if(headPos.x<0||headPos.x>=COLS||headPos.z<0||headPos.z>=ROWS){finish();return}
      const ate=headPos.x===fruitData.x&&headPos.z===fruitData.z;
      const body=ate?snake:snake.slice(0,-1);
      if(body.some(p=>p.x===headPos.x&&p.z===headPos.z)){finish();return}
      previousSnake=snake.map(p=>({...p}));
      snake.unshift(headPos);
      if(ate){score++;makeFruit();hud()}else snake.pop();
      syncBodies();
    }

    window.addEventListener("keydown",e=>{
      const k=e.key.toLowerCase();
      if(["arrowup","arrowdown","arrowleft","arrowright"," "].includes(k))e.preventDefault();
      if(k==="b"){reset();return}
      if(k==="a"){paletteIndex=(paletteIndex+1)%palette.length;snakeMat.color.setHex(palette[paletteIndex]);return}
      if(k==="arrowup"||k==="w")setDirection(0,-1);
      if(k==="arrowdown"||k==="s")setDirection(0,1);
      if(k==="arrowleft"||k==="a")setDirection(-1,0);
      if(k==="arrowright"||k==="d")setDirection(1,0);
    });

    const raycaster=new THREE.Raycaster(),mouseNdc=new THREE.Vector2(),plane=new THREE.Plane(new THREE.Vector3(0,1,0),-.1),hit=new THREE.Vector3();
    canvas.addEventListener("pointermove",e=>{
      if(e.pointerType==="mouse"&&e.pointerType&&hit){
        const r=canvas.getBoundingClientRect();
        mouseNdc.x=((e.clientX-r.left)/r.width)*2-1;
        mouseNdc.y=-((e.clientY-r.top)/r.height)*2+1;
        raycaster.setFromCamera(mouseNdc,camera);
        if(raycaster.ray.intersectPlane(plane,hit)){
          const gx=Math.round(hit.x/CELL+(COLS-1)/2),gz=Math.round(hit.z/CELL+(ROWS-1)/2);
          if(gx>=0&&gx<COLS&&gz>=0&&gz<ROWS)mouseTarget={x:gx,z:gz};
        }
      }
    });
    canvas.addEventListener("pointerdown",e=>{if(e.pointerType==="touch")swipeStart={x:e.clientX,y:e.clientY}});
    canvas.addEventListener("pointerup",e=>{
      if(e.pointerType!=="touch"||!swipeStart)return;
      const dx=e.clientX-swipeStart.x,dy=e.clientY-swipeStart.y;swipeStart=null;
      if(Math.max(Math.abs(dx),Math.abs(dy))<16)return;
      if(Math.abs(dx)>Math.abs(dy))setDirection(dx>0?1:-1,0);else setDirection(0,dy>0?1:-1);
    });
    function bind(id,x,z){document.getElementById(id).addEventListener("pointerdown",e=>{e.preventDefault();setDirection(x,z)})}
    bind("up",0,-1);bind("down",0,1);bind("left",-1,0);bind("right",1,0);
    document.getElementById("restartBtn").addEventListener("click",reset);
    document.getElementById("restartOverlay").addEventListener("click",reset);
    document.getElementById("colorBtn").addEventListener("click",()=>{paletteIndex=(paletteIndex+1)%palette.length;snakeMat.color.setHex(palette[paletteIndex])});

    function resize(){
      const w=Math.max(300,canvas.clientWidth),h=Math.max(220,canvas.clientHeight);
      renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();
    }
    new ResizeObserver(resize).observe(canvas);resize();
    function render(now,alpha){
      const from=previousSnake[0]||snake[0],to=snake[0];
      const a=world(from),b=world(to);
      head.position.set(THREE.MathUtils.lerp(a.x,b.x,alpha),.56+Math.sin(now*.006)*.025,THREE.MathUtils.lerp(a.z,b.z,alpha));
      head.rotation.y=direction.x===1?Math.PI/2:direction.x===-1?-Math.PI/2:direction.z===-1?Math.PI:0;
      for(let i=1;i<snake.length;i++){
        const f=previousSnake[i]||previousSnake[previousSnake.length-1]||snake[i],t=snake[i];
        const af=world(f),bt=world(t),mesh=bodyMeshes[i-1];
        mesh.position.set(THREE.MathUtils.lerp(af.x,bt.x,alpha),.49+Math.sin(now*.006-i*.45)*.018,THREE.MathUtils.lerp(af.z,bt.z,alpha));
        const taper=Math.max(.72,1-i*.006);mesh.scale.set(taper,.78*taper,taper);
      }
      if(fruitGroup){fruitGroup.rotation.y=now*.0009;fruitGroup.position.y=.72+Math.sin(now*.0035)*.10;if(fruitLight)fruitLight.intensity=2.8+Math.sin(now*.005)*.65}
      renderer.render(scene,camera);
    }
    function animate(now){
      requestAnimationFrame(animate);
      if(!ended&&now-lastTick>=interval()){step();lastTick=now}
      render(now,ended?1:Math.min(1,(now-lastTick)/interval()));
    }
    reset();requestAnimationFrame(animate);
  </script>
</body>
</html>"""

components.html(GAME_HTML, height=940, scrolling=False)

st.markdown(
    "<div style='text-align:center;color:#91bcb7;font:10px Georgia,serif;letter-spacing:.13em;padding:0 0 8px'>UMA PEQUENA AVENTURA EM UM JARDIM ENCANTADO</div>",
    unsafe_allow_html=True,
)
