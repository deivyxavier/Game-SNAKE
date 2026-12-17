import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Lenda das Cobrinhas | Jardim Celestial", page_icon="🐍", layout="wide", initial_sidebar_state="collapsed")

st.markdown('''
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;800&family=Nunito:wght@400;600;700;800&display=swap');
html,body,[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 50% 0%,#183b45 0%,#0a1728 52%,#070d19 100%)}
[data-testid="stHeader"],[data-testid="stToolbar"]{visibility:hidden}
.block-container{padding:1rem 1rem .5rem;max-width:1200px}
.game-title{text-align:center;color:#f5e6b8;font-family:Cinzel,serif;font-weight:800;letter-spacing:.12em;font-size:clamp(22px,4vw,38px);text-shadow:0 0 22px #75e4ce66;margin:0 0 4px}
.game-sub{text-align:center;color:#9bc9c2;font:600 12px Nunito,sans-serif;letter-spacing:.18em;margin:0 0 12px}
.foot{text-align:center;color:#719b9b;font:11px Nunito,sans-serif;letter-spacing:.12em;margin-top:8px}
</style>
<div class="game-title">✦ LENDA DAS COBRINHAS ✦</div>
<div class="game-sub">JARDIM CELESTIAL · UMA AVENTURA ENCANTADA</div>
''', unsafe_allow_html=True)

GAME_HTML = r'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#071522;color:#f6e9c6;font-family:Arial,sans-serif}
#shell{width:100%;height:100%;min-height:680px;display:flex;flex-direction:column;gap:10px;padding:10px;background:radial-gradient(ellipse at 50% 10%,#244b50 0%,#102638 48%,#091523 100%)}
#hud{display:flex;justify-content:center;align-items:center;gap:12px;flex-wrap:wrap}
.stat{min-width:105px;text-align:center;padding:8px 16px;border:1px solid #d7c58b66;border-radius:14px;background:linear-gradient(145deg,#193b43dd,#102431dd);box-shadow:0 5px 18px #0005}
.stat small{display:block;color:#a6c9bd;font-size:10px;letter-spacing:.16em;font-weight:800}.stat strong{font-family:Georgia,serif;color:#ffe7a8;font-size:22px}
#stage{position:relative;flex:1;min-height:430px;border:1px solid #d6c28a88;border-radius:18px;overflow:hidden;box-shadow:0 12px 35px #0008,inset 0 0 40px #8fffe322;background:#0b2530}
#view{width:100%;height:100%;display:block;touch-action:none}
#banner{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;background:#071522aa;text-align:center;padding:20px;backdrop-filter:blur(4px)}
#banner h2{font:800 clamp(22px,4vw,36px) Georgia,serif;color:#ffe7ad;letter-spacing:.1em;margin:0 0 8px;text-shadow:0 0 20px #5fffd8}
#banner p{color:#c2ded1;margin:0 0 18px}.goldbtn{border:1px solid #ffe4a0;border-radius:999px;padding:11px 24px;color:#172b31;font-weight:900;background:linear-gradient(135deg,#fff0bd,#c9a85f);cursor:pointer;box-shadow:0 5px 20px #0006}
#toolbar{display:flex;justify-content:center;gap:8px;flex-wrap:wrap}.tool{border:1px solid #9ccfc088;border-radius:12px;background:#153744;color:#e4f2dc;padding:9px 14px;font-weight:800;cursor:pointer}
#controls{display:none;grid-template-columns:repeat(3,52px);grid-template-rows:repeat(2,45px);gap:5px;justify-content:center}
.arrow{border:1px solid #c9d9a888;border-radius:12px;background:#1b4550;color:#fff0bd;font-size:20px;font-weight:900;touch-action:manipulation}
#up{grid-column:2;grid-row:1}#left{grid-column:1;grid-row:2}#down{grid-column:2;grid-row:2}#right{grid-column:3;grid-row:2}
@media(max-width:700px){#shell{min-height:720px}#controls{display:grid}.stat{min-width:88px;padding:6px 10px}}
.hint{text-align:center;color:#a3c8bd;font-size:11px;letter-spacing:.06em}
</style></head><body>
<div id="shell">
<div id="hud"><div class="stat"><small>PONTUAÇÃO</small><strong id="score">0</strong></div><div class="stat"><small>RECORDE</small><strong id="best">0</strong></div><div class="stat"><small>VELOCIDADE</small><strong id="speed">1x</strong></div></div>
<div id="stage"><canvas id="view"></canvas><div id="banner"><h2>JARDIM CELESTIAL</h2><p>Recolha as frutas mágicas e cresça sem colidir!</p><button class="goldbtn" id="startBtn">COMEÇAR A AVENTURA</button></div></div>
<div id="toolbar"><button class="tool" id="pauseBtn">Ⅱ Pausar</button><button class="tool" id="restartBtn">↻ Reiniciar</button><button class="tool" id="themeBtn">✧ Mudar aparência</button></div>
<div id="controls"><button class="arrow" id="up">▲</button><button class="arrow" id="left">◀</button><button class="arrow" id="down">▼</button><button class="arrow" id="right">▶</button></div>
<div class="hint">SETAS / WASD PARA MOVER · ESPAÇO PARA PAUSAR · R PARA REINICIAR</div>
</div>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const canvas=document.getElementById('view'),stage=document.getElementById('stage');
const scoreEl=document.getElementById('score'),bestEl=document.getElementById('best'),speedEl=document.getElementById('speed'),banner=document.getElementById('banner');
let renderer;
try{renderer=new THREE.WebGLRenderer({canvas,antialias:true});renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.shadowMap.enabled=true;renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping}
catch(e){banner.innerHTML='<h2>WEBGL NÃO DISPONÍVEL</h2><p>Ative a aceleração de hardware do navegador e recarregue.</p>';throw e}
