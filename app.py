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
      .block-container { max-width: 1180px; padding: .55rem .7rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style="text-align:center; padding: 4px 0 10px;">
      <div style="letter-spacing:.32em; text-transform:uppercase; font: 11px Georgia,serif; color:#9ed8d3;">
        aventura • magia • jardim celestial
      </div>
      <h1 style="margin:5px 0 0; color:#f4e6bf; font: 700 clamp(25px,4vw,38px) Georgia,serif; text-shadow:0 2px 16px #77d9d077;">
        A LENDA DAS COBRINHAS
      </h1>
    </div>
    """,
    unsafe_allow_html=True,
)

GAME_HTML = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<style>
  :root {
    --gold: #e9cf91;
    --gold-light: #fff0c9;
    --aqua: #9ce6df;
    --ink: #102536;
    --panel: rgba(14, 35, 51, .94);
  }
  * { box-sizing: border-box; }
  html, body { margin:0; width:100%; background:transparent; color:#f5ebd4; font-family: Georgia, 'Times New Roman', serif; }
  body { overflow:hidden; user-select:none; -webkit-user-select:none; }
  .shell { width:100%; max-width:1100px; margin:0 auto; padding:7px 8px 10px; }
  .ornate-panel {
    position:relative; border:1px solid rgba(232,205,143,.72); border-radius:17px;
    background:linear-gradient(135deg, rgba(28,61,75,.96), rgba(10,27,43,.98) 60%, rgba(20,46,59,.97));
    box-shadow:0 12px 34px #0008, inset 0 0 0 3px rgba(231,205,150,.09), inset 0 0 28px #8edbd20d;
    padding:10px;
  }
  .ornate-panel:before, .ornate-panel:after {
    content:'✧'; position:absolute; color:var(--gold-light); font-size:18px; top:7px; opacity:.85;
  }
  .ornate-panel:before { left:10px; } .ornate-panel:after { right:10px; }
  .topline { display:flex; align-items:center; justify-content:space-between; gap:8px; padding:3px 17px 10px; }
  .chapter { color:#b9d8d1; font:10px Arial,sans-serif; letter-spacing:.22em; text-transform:uppercase; }
  .rank { color:#f2dba5; font:11px Arial,sans-serif; letter-spacing:.1em; }
  .stats { display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin-bottom:9px; }
  .stat { text-align:center; padding:8px 4px 7px; border:1px solid #bda87575; border-radius:10px;
    background:linear-gradient(145deg,#264b5b,#10293b); box-shadow:inset 0 1px #fff2, 0 4px 12px #0004; }
  .stat small { display:block; color:#b8d9d4; font:9px Arial,sans-serif; letter-spacing:.13em; margin-bottom:4px; }
  .stat strong { color:#f4dfa9; font:700 clamp(17px,3vw,24px) Georgia,serif; text-shadow:0 0 12px #edd69a55; }
  .arena-wrap { position:relative; overflow:hidden; border-radius:12px; border:1px solid #d6bd827a; background:#0a1b28; box-shadow:0 7px 24px #0009, inset 0 0 20px #70c6c522; }
  #scene { display:block; width:100%; aspect-ratio: 1.48 / 1; touch-action:none; outline:none; }
  .overlay { position:absolute; inset:0; display:none; align-items:center; justify-content:center; flex-direction:column; text-align:center;
    padding:18px; background:linear-gradient(135deg,rgba(5,18,29,.90),rgba(14,39,52,.91)); backdrop-filter:blur(5px); }
  .overlay .sigil { color:#f3d99f; font-size:30px; margin-bottom:3px; }
  .overlay h2 { color:#f4dfb0; font:700 clamp(27px,5vw,44px) Georgia,serif; letter-spacing:.08em; margin:5px; text-shadow:0 0 18px #b9e8df88; }
  .overlay p { color:#c5e4dc; font:15px Arial,sans-serif; margin:8px 0 17px; }
  .btn-row { display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-top:10px; }
  button { border:1px solid #ead59f; color:#f8efd9; border-radius:9px; padding:10px 15px; cursor:pointer; font: bold 12px Arial,sans-serif; letter-spacing:.05em;
    background:linear-gradient(180deg,#4c7b7e,#244a5a); box-shadow:inset 0 1px #fff4,0 4px 10px #0007; touch-action:manipulation; }
  button:active { transform:translateY(1px); }
  button.gold { color:#263a3d; background:linear-gradient(180deg,#f5e4b6,#c9a968); }
  .mobile-pad { display:none; justify-content:center; margin:10px auto 0; }
  .pad { display:grid; grid-template-columns:47px 47px 47px; grid-template-rows:43px 43px 43px; gap:4px; }
  .pad button { padding:0; font-size:18px; border-radius:10px; background:linear-gradient(180deg,#365e6a,#183646); }
  .up {grid-column:2;grid-row:1}.left {grid-column:1;grid-row:2}.down {grid-column:2;grid-row:2}.right {grid-column:3;grid-row:2}
  .hint { text-align:center; color:#a9c9c5; font:10px Arial,sans-serif; letter-spacing:.04em; line-height:1.7; padding:8px 6px 1px; }
  .webgl-error { display:none; padding:20px; text-align:center; color:#f4dca8; font:14px Arial,sans-serif; }
  @media (max-width:700px) { .mobile-pad { display:flex; } .shell { padding:3px 3px 8px; } .ornate-panel { padding:7px; } .topline { padding-bottom:7px; } .chapter { font-size:8px; } .rank { font-size:9px; } .hint { font-size:9px; } }
</style>
</head>
<body>
<div class="shell">
  <div class="ornate-panel">
    <div class="topline">
      <div class="chapter">✦ capítulo I · bosque das águas ✦</div>
      <div class="rank">✧ EXPEDIÇÃO ✧</div>
    </div>
    <div class="stats">
      <div class="stat"><small>✧ PONTUAÇÃO ✧</small><strong id="score">0</strong></div>
      <div class="stat"><small>✧ FRUTAS ✧</small><strong id="fruitCount">0</strong></div>
      <div class="stat"><small>✧ RITMO ✧</small><strong id="speed">1.0×</strong></div>
    </div>
    <div class="arena-wrap">
      <canvas id="scene" aria-label="Jogo 3D das cobrinhas"></canvas>
      <div class="overlay" id="gameOver">
        <div class="sigil">✧ ❖ ✧</div>
        <h2>FIM DE JOGO</h2>
        <p id="finalScore">Sua jornada terminou com 0 frutas.</p>
        <button class="gold" id="restartOverlay">↻ RECOMEÇAR A JORNADA</button>
      </div>
      <div class="webgl-error" id="webglError">Não foi possível iniciar o WebGL neste navegador. Atualize o navegador ou tente outro dispositivo.</div>
    </div>
    <div class="btn-row">
      <button id="colorBtn">✿ MUDAR COR DA COBRA</button>
      <button class="gold" id="restartBtn">↻ NOVA JORNADA</button>
    </div>
    <div class="mobile-pad" aria-label="Controles direcionais">
      <div class="pad">
        <button class="up" id="up">▲</button>
        <button class="left" id="left">◀</button>
        <button class="down" id="down">▼</button>
        <button class="right" id="right">▶</button>
      </div>
    </div>
    <div class="hint">DESLIZE O DEDO OU USE AS SETAS NO CELULAR · MOUSE GUIA A COBRINHA NO COMPUTADOR<br>TECLADO: SETAS / WASD · A: TROCAR LAÇO · B: REINICIAR</div>
  </div>
</div>

<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js';

// ------------------------------------------------------------
// Cena 3D real com Three.js (WebGL)
// ------------------------------------------------------------
const canvas = document.getElementById('scene');
const errorBox = document.getElementById('webglError');
const COLS = 18, ROWS = 14, CELL = 1.0;
const halfW = (COLS - 1) * CELL / 2;
const halfD = (ROWS - 1) * CELL / 2;
const GOLD = 0xe8cc8c;

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' });
} catch (err) {
  errorBox.style.display = 'block';
  throw err;
}
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.6));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.12;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x0b2231);
scene.fog = new THREE.Fog(0x0b2231, 24, 48);

const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 100);
camera.position.set(0, 16, 14);
camera.lookAt(0, 0, 0);

scene.add(new THREE.HemisphereLight(0xc9f3ef, 0x172638, 1.65));
const keyLight = new THREE.DirectionalLight(0xffe6b5, 2.6);
keyLight.position.set(-8, 17, 10);
keyLight.castShadow = true;
keyLight.shadow.mapSize.set(1024, 1024);
keyLight.shadow.camera.left = -14;
keyLight.shadow.camera.right = 14;
keyLight.shadow.camera.top = 13;
keyLight.shadow.camera.bottom = -13;
keyLight.shadow.bias = -0.0003;
scene.add(keyLight);
const aquaLight = new THREE.PointLight(0x55d9d0, 28, 22);
aquaLight.position.set(7, 5, -5);
scene.add(aquaLight);
const warmLight = new THREE.PointLight(0xf2bd76, 18, 18);
warmLight.position.set(-7, 4, 6);
scene.add(warmLight);

const materials = {
  floor: new THREE.MeshStandardMaterial({ color: 0x102b3a, roughness: 0.88, metalness: 0.22 }),
  tileA: new THREE.MeshStandardMaterial({ color: 0x254657, roughness: 0.72, metalness: 0.25 }),
  tileB: new THREE.MeshStandardMaterial({ color: 0x1b394a, roughness: 0.76, metalness: 0.2 }),
  gold: new THREE.MeshStandardMaterial({ color: 0xc9a762, metalness: 0.75, roughness: 0.28 }),
  rail: new THREE.MeshStandardMaterial({ color: 0x284b58, metalness: 0.58, roughness: 0.38 }),
};

// Piso e tabuleiro em placas 3D
const floor = new THREE.Mesh(new THREE.PlaneGeometry(24, 20), materials.floor);
floor.rotation.x = -Math.PI / 2;
floor.position.y = -0.19;
floor.receiveShadow = true;
scene.add(floor);
const tileGeo = new THREE.BoxGeometry(0.96, 0.22, 0.96);
for (let z = 0; z < ROWS; z++) {
  for (let x = 0; x < COLS; x++) {
    const tile = new THREE.Mesh(tileGeo, (x + z) % 2 ? materials.tileA : materials.tileB);
    tile.position.set((x - (COLS - 1) / 2) * CELL, -0.045, (z - (ROWS - 1) / 2) * CELL);
    tile.receiveShadow = true;
    tile.castShadow = true;
    scene.add(tile);
  }
}

// Moldura dourada do tabuleiro
function addRail(x, z, sx, sz) {
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(sx, 0.20, sz), materials.rail);
  mesh.position.set(x, 0.02, z);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  scene.add(mesh);
  const trim = new THREE.Mesh(new THREE.BoxGeometry(sx, 0.035, sz), materials.gold);
  trim.position.set(x, 0.135, z);
  scene.add(trim);
}
addRail(0, -7.55, 19.1, 0.18);
addRail(0, 7.55, 19.1, 0.18);
addRail(-9.55, 0, 0.18, 15.2);
addRail(9.55, 0, 0.18, 15.2);

// Medalhões discretos nos quatro cantos
const medallionGeo = new THREE.TorusGeometry(0.36, 0.035, 8, 28);
for (const x of [-9.2, 9.2]) {
  for (const z of [-7.2, 7.2]) {
    const med = new THREE.Mesh(medallionGeo, materials.gold);
    med.rotation.x = Math.PI / 2;
    med.position.set(x, 0.22, z);
    scene.add(med);
    const gem = new THREE.Mesh(new THREE.OctahedronGeometry(0.22, 0), new THREE.MeshStandardMaterial({ color: 0x75d8d0, emissive: 0x236d72, emissiveIntensity: 0.8, metalness: 0.55, roughness: 0.2 }));
    gem.position.set(x, 0.62, z);
    gem.castShadow = true;
    scene.add(gem);
  }
}

// Símbolo mágico no centro, sob o percurso
const runeMat = new THREE.MeshBasicMaterial({ color: 0x79cfc5, transparent: true, opacity: 0.18, side: THREE.DoubleSide });
const rune = new THREE.Mesh(new THREE.RingGeometry(2.2, 2.28, 64), runeMat);
rune.rotation.x = -Math.PI / 2;
rune.position.y = 0.078;
scene.add(rune);
const runeInner = new THREE.Mesh(new THREE.RingGeometry(1.05, 1.09, 48), new THREE.MeshBasicMaterial({ color: GOLD, transparent: true, opacity: 0.2, side: THREE.DoubleSide }));
runeInner.rotation.x = -Math.PI / 2;
runeInner.position.y = 0.08;
scene.add(runeInner);

// Cristais decorativos ao redor do tabuleiro
const crystalGeo = new THREE.OctahedronGeometry(0.5, 0);
const crystalMat = new THREE.MeshPhysicalMaterial({ color: 0x65d8d5, emissive: 0x164c5c, emissiveIntensity: 0.65, metalness: 0.45, roughness: 0.12, transmission: 0.15, transparent: true, opacity: 0.92 });
const crystals = [];
for (const p of [[-10.4, -5.7], [10.4, -5.7], [-10.4, 5.7], [10.4, 5.7]]) {
  const c = new THREE.Mesh(crystalGeo, crystalMat);
  c.position.set(p[0], 0.8, p[1]);
  c.scale.set(0.72, 1.55, 0.72);
  c.castShadow = true;
  scene.add(c);
  crystals.push(c);
}

// Poeira estelar flutuante
const particlePositions = [];
for (let i = 0; i < 125; i++) {
  particlePositions.push((Math.random() - 0.5) * 25, 1.4 + Math.random() * 6, (Math.random() - 0.5) * 21);
}
const particleGeometry = new THREE.BufferGeometry();
particleGeometry.setAttribute('position', new THREE.Float32BufferAttribute(particlePositions, 3));
const particles = new THREE.Points(particleGeometry, new THREE.PointsMaterial({ color: 0xb4e8dc, size: 0.055, transparent: true, opacity: 0.65, sizeAttenuation: true }));
scene.add(particles);

// ------------------------------------------------------------
// Cobra 3D com cabeça, olhos e laço modelado em geometria
// ------------------------------------------------------------
const snakePalette = [0x62d5ae, 0x70bce9, 0xe88bb9, 0xe9bf70, 0xb59aee, 0x73d8d8, 0xe8d77b];
let paletteIndex = 0;
const snakeMaterial = new THREE.MeshPhysicalMaterial({ color: snakePalette[paletteIndex], roughness: 0.25, metalness: 0.16, clearcoat: 0.85, clearcoatRoughness: 0.18 });
const headGeometry = new THREE.SphereGeometry(0.58, 32, 24);
const bodyGeometry = new THREE.SphereGeometry(0.53, 24, 18);
const eyeWhite = new THREE.MeshStandardMaterial({ color: 0xfff7e8, roughness: 0.2 });
const eyeDark = new THREE.MeshStandardMaterial({ color: 0x142433, roughness: 0.18 });
const bowPink = new THREE.MeshPhysicalMaterial({ color: 0xf28fbd, roughness: 0.22, metalness: 0.23, clearcoat: 1 });
const bowLight = new THREE.MeshStandardMaterial({ color: 0xffdce9, metalness: 0.25, roughness: 0.18 });
const bowGold = new THREE.MeshStandardMaterial({ color: 0xf5d38a, metalness: 0.75, roughness: 0.22 });

const headGroup = new THREE.Group();
const headBall = new THREE.Mesh(headGeometry, snakeMaterial);
headBall.scale.set(1.03, 0.80, 1.0);
headBall.castShadow = true;
headBall.receiveShadow = true;
headGroup.add(headBall);

function addEye(x) {
  const white = new THREE.Mesh(new THREE.SphereGeometry(0.105, 16, 12), eyeWhite);
  white.position.set(x, 0.105, 0.43);
  white.castShadow = true;
  headGroup.add(white);
  const pupil = new THREE.Mesh(new THREE.SphereGeometry(0.052, 14, 10), eyeDark);
  pupil.position.set(x + 0.012, 0.105, 0.515);
  headGroup.add(pupil);
  const glint = new THREE.Mesh(new THREE.SphereGeometry(0.018, 8, 8), eyeWhite);
  glint.position.set(x - 0.008, 0.135, 0.552);
  headGroup.add(glint);
}
addEye(-0.205);
addEye(0.205);

// Laço com duas alças volumétricas, nó e pontas
const lobeGeometry = new THREE.SphereGeometry(1, 24, 18);
const bowL = new THREE.Mesh(lobeGeometry, bowPink);
bowL.scale.set(0.245, 0.105, 0.30);
bowL.position.set(-0.245, 0.43, -0.10);
bowL.rotation.z = -0.35;
bowL.castShadow = true;
headGroup.add(bowL);
const bowR = new THREE.Mesh(lobeGeometry, bowPink);
bowR.scale.set(0.245, 0.105, 0.30);
bowR.position.set(0.245, 0.43, -0.10);
bowR.rotation.z = 0.35;
bowR.castShadow = true;
headGroup.add(bowR);
const bowKnot = new THREE.Mesh(new THREE.SphereGeometry(0.105, 18, 14), bowLight);
bowKnot.position.set(0, 0.44, -0.10);
bowKnot.castShadow = true;
headGroup.add(bowKnot);
const bowGem = new THREE.Mesh(new THREE.OctahedronGeometry(0.075, 0), bowGold);
bowGem.position.set(0, 0.48, -0.105);
headGroup.add(bowGem);
for (const side of [-1, 1]) {
  const tail = new THREE.Mesh(new THREE.ConeGeometry(0.095, 0.30, 4), bowPink);
  tail.position.set(side * 0.13, 0.30, -0.39);
  tail.rotation.x = -Math.PI / 2;
  tail.rotation.z = side * 0.22;
  tail.castShadow = true;
  headGroup.add(tail);
}
scene.add(headGroup);

const bodyMeshes = [];
function ensureBodyMeshes(count) {
  while (bodyMeshes.length < count) {
    const mesh = new THREE.Mesh(bodyGeometry, snakeMaterial);
    mesh.scale.set(1.0, 0.78, 1.0);
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    scene.add(mesh);
    bodyMeshes.push(mesh);
  }
  while (bodyMeshes.length > count) {
    const mesh = bodyMeshes.pop();
    scene.remove(mesh);
    mesh.geometry.dispose();
  }
}

// ------------------------------------------------------------
// Frutas 3D mágicas
// ------------------------------------------------------------
const fruitColors = [0xff6379, 0xffb04d, 0xf4dc62, 0xb795ff, 0x67dce2, 0xf28fbd, 0x9bdc79];
let fruitGroup = null;
let fruitLight = null;
let fruitData = null;
function makeFruit() {
  let p;
  do {
    p = { x: Math.floor(Math.random() * COLS), z: Math.floor(Math.random() * ROWS) };
  } while (snake.some(s => s.x === p.x && s.z === p.z));
  const color = fruitColors[Math.floor(Math.random() * fruitColors.length)];
  const kind = Math.floor(Math.random() * 4);
  fruitData = { ...p, color, kind };
  if (fruitGroup) scene.remove(fruitGroup);
  if (fruitLight) scene.remove(fruitLight);
  fruitGroup = new THREE.Group();
  const fruitMat = new THREE.MeshPhysicalMaterial({ color, emissive: color, emissiveIntensity: 0.20, roughness: 0.19, metalness: 0.12, clearcoat: 1 });
  let geo;
  if (kind === 0) geo = new THREE.SphereGeometry(0.34, 28, 22);
  else if (kind === 1) geo = new THREE.DodecahedronGeometry(0.37, 0);
  else if (kind === 2) geo = new THREE.IcosahedronGeometry(0.37, 0);
  else geo = new THREE.OctahedronGeometry(0.39, 0);
  const fruit = new THREE.Mesh(geo, fruitMat);
  fruit.castShadow = true;
  fruitGroup.add(fruit);
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.045, 0.20, 8), new THREE.MeshStandardMaterial({ color: 0x815b3a, roughness: 0.8 }));
  stem.position.y = 0.34;
  stem.rotation.z = -0.18;
  fruitGroup.add(stem);
  const leaf = new THREE.Mesh(new THREE.SphereGeometry(0.13, 14, 10), new THREE.MeshStandardMaterial({ color: 0x75c985, roughness: 0.36 }));
  leaf.scale.set(1.3, 0.30, 0.62);
  leaf.position.set(0.12, 0.36, 0);
  leaf.rotation.z = 0.36;
  fruitGroup.add(leaf);
  const halo = new THREE.Mesh(new THREE.TorusGeometry(0.48, 0.018, 8, 36), new THREE.MeshBasicMaterial({ color: GOLD, transparent: true, opacity: 0.62 }));
  halo.rotation.x = Math.PI / 2;
  halo.position.y = -0.18;
  fruitGroup.add(halo);
  const wx = (p.x - (COLS - 1) / 2) * CELL;
  const wz = (p.z - (ROWS - 1) / 2) * CELL;
  fruitGroup.position.set(wx, 0.70, wz);
  scene.add(fruitGroup);
  fruitLight = new THREE.PointLight(color, 3.2, 3.5);
  fruitLight.position.set(wx, 1.0, wz);
  scene.add(fruitLight);
}

// ------------------------------------------------------------
// Estado e regras do jogo
// ------------------------------------------------------------
let snake = [];
let previousSnake = [];
let direction = { x: 1, z: 0 };
let nextDirection = { x: 1, z: 0 };
let score = 0;
let gameOver = false;
let lastTick = performance.now();
let mouseGridTarget = null;
let swipeStart = null;

function gridToWorld(p) {
  return {
    x: (p.x - (COLS - 1) / 2) * CELL,
    z: (p.z - (ROWS - 1) / 2) * CELL,
  };
}
function getInterval() {
  return Math.max(78, 215 - (snake.length - 3) * 4.2);
}
function updateHud() {
  document.getElementById('score').textContent = score;
  document.getElementById('fruitCount').textContent = score;
  document.getElementById('speed').textContent = (215 / getInterval()).toFixed(1) + '×';
}
function setDirection(x, z) {
  if (gameOver) return;
  if (x === -direction.x && z === -direction.z) return;
  if (x === -nextDirection.x && z === -nextDirection.z) return;
  nextDirection = { x, z };
}
function changeSnakeColor() {
  if (gameOver) return;
  paletteIndex = (paletteIndex + 1) % snakePalette.length;
  snakeMaterial.color.setHex(snakePalette[paletteIndex]);
}
function resetGame() {
  snake = [ {x:4,z:7}, {x:3,z:7}, {x:2,z:7} ];
  previousSnake = snake.map(p => ({...p}));
  direction = {x:1,z:0};
  nextDirection = {x:1,z:0};
  score = 0;
  gameOver = false;
  mouseGridTarget = null;
  document.getElementById('gameOver').style.display = 'none';
  ensureBodyMeshes(snake.length - 1);
  makeFruit();
  updateHud();
  lastTick = performance.now();
  renderScene(lastTick, 1);
}
function finishGame() {
  gameOver = true;
  document.getElementById('finalScore').textContent = `Você coletou ${score} ${score === 1 ? 'fruta' : 'frutas'} nesta jornada.`;
  document.getElementById('gameOver').style.display = 'flex';
}
function steerToMouse() {
  if (!mouseGridTarget || gameOver) return;
  const h = snake[0];
  const dx = mouseGridTarget.x - h.x;
  const dz = mouseGridTarget.z - h.z;
  if (Math.abs(dx) < 1 && Math.abs(dz) < 1) return;
  const candidates = Math.abs(dx) >= Math.abs(dz)
    ? [{x:Math.sign(dx),z:0},{x:0,z:Math.sign(dz)}]
    : [{x:0,z:Math.sign(dz)},{x:Math.sign(dx),z:0}];
  for (const d of candidates) {
    if ((d.x || d.z) && !(d.x === -direction.x && d.z === -direction.z)) {
      setDirection(d.x, d.z);
      break;
    }
  }
}
function gameStep() {
  if (gameOver) return;
  steerToMouse();
  direction = {...nextDirection};
  const head = { x: snake[0].x + direction.x, z: snake[0].z + direction.z };
  if (head.x < 0 || head.x >= COLS || head.z < 0 || head.z >= ROWS) {
    finishGame(); return;
  }
  const ate = head.x === fruitData.x && head.z === fruitData.z;
  const bodyToCheck = ate ? snake : snake.slice(0, -1);
  if (bodyToCheck.some(p => p.x === head.x && p.z === head.z)) {
    finishGame(); return;
  }
  previousSnake = snake.map(p => ({...p}));
  snake.unshift(head);
  if (ate) {
    score += 1;
    makeFruit();
    updateHud();
  } else {
    snake.pop();
  }
  ensureBodyMeshes(snake.length - 1);
}

// ------------------------------------------------------------
// Entrada: teclado, mouse, gestos e botões de toque
// ------------------------------------------------------------
window.addEventListener('keydown', (e) => {
  const k = e.key.toLowerCase();
  if (['arrowup','arrowdown','arrowleft','arrowright',' '].includes(k)) e.preventDefault();
  if (k === 'b') { resetGame(); return; }
  if (k === 'a') { changeSnakeColor(); return; }
  if (k === 'arrowup' || k === 'w') setDirection(0, -1);
  if (k === 'arrowdown' || k === 's') setDirection(0, 1);
  if (k === 'arrowleft') setDirection(-1, 0);
  if (k === 'arrowright' || k === 'd') setDirection(1, 0);
});

const raycaster = new THREE.Raycaster();
const mouseNdc = new THREE.Vector2();
const groundPlane = new THREE.Plane(new THREE.Vector3(0,1,0), -0.10);
const hitPoint = new THREE.Vector3();
canvas.addEventListener('pointermove', (e) => {
  if (e.pointerType !== 'mouse' || gameOver) return;
  const rect = canvas.getBoundingClientRect();
  mouseNdc.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
  mouseNdc.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
  raycaster.setFromCamera(mouseNdc, camera);
  if (raycaster.ray.intersectPlane(groundPlane, hitPoint)) {
    const gx = Math.round(hitPoint.x / CELL + (COLS - 1) / 2);
    const gz = Math.round(hitPoint.z / CELL + (ROWS - 1) / 2);
    if (gx >= 0 && gx < COLS && gz >= 0 && gz < ROWS) mouseGridTarget = {x:gx,z:gz};
  }
});
canvas.addEventListener('pointerdown', (e) => {
  if (e.pointerType === 'touch') swipeStart = {x:e.clientX,y:e.clientY};
});
canvas.addEventListener('pointerup', (e) => {
  if (e.pointerType !== 'touch' || !swipeStart) return;
  const dx = e.clientX - swipeStart.x;
  const dy = e.clientY - swipeStart.y;
  swipeStart = null;
  if (Math.max(Math.abs(dx), Math.abs(dy)) < 16) return;
  if (Math.abs(dx) > Math.abs(dy)) setDirection(dx > 0 ? 1 : -1, 0);
  else setDirection(0, dy > 0 ? 1 : -1);
});
canvas.addEventListener('pointercancel', () => { swipeStart = null; });
function bindPad(id, x, z) {
  document.getElementById(id).addEventListener('pointerdown', (e) => { e.preventDefault(); setDirection(x,z); });
}
bindPad('up',0,-1); bindPad('down',0,1); bindPad('left',-1,0); bindPad('right',1,0);
document.getElementById('restartBtn').addEventListener('click', resetGame);
document.getElementById('restartOverlay').addEventListener('click', resetGame);
document.getElementById('colorBtn').addEventListener('click', changeSnakeColor);

// ------------------------------------------------------------
// Renderização suave dos modelos 3D
// ------------------------------------------------------------
function renderSnake(alpha, now) {
  const headFrom = previousSnake[0] || snake[0];
  const headTo = snake[0];
  const hx = THREE.MathUtils.lerp(gridToWorld(headFrom).x, gridToWorld(headTo).x, alpha);
  const hz = THREE.MathUtils.lerp(gridToWorld(headFrom).z, gridToWorld(headTo).z, alpha);
  headGroup.position.set(hx, 0.56 + Math.sin(now * 0.006) * 0.025, hz);
  headGroup.rotation.y = direction.x === 1 ? Math.PI/2 : direction.x === -1 ? -Math.PI/2 : direction.z === -1 ? Math.PI : 0;
  for (let i = 1; i < snake.length; i++) {
    const from = previousSnake[i] || previousSnake[previousSnake.length - 1] || snake[i];
    const to = snake[i];
    const a = gridToWorld(from), b = gridToWorld(to);
    const mesh = bodyMeshes[i-1];
    mesh.position.set(THREE.MathUtils.lerp(a.x,b.x,alpha), 0.49 + Math.sin(now*0.006 - i*0.45)*0.018, THREE.MathUtils.lerp(a.z,b.z,alpha));
    const taper = Math.max(0.72, 1 - i * 0.006);
    mesh.scale.set(taper, 0.78*taper, taper);
  }
}
function renderScene(now, alpha) {
  renderSnake(alpha, now);
  if (fruitGroup) {
    fruitGroup.rotation.y = now * 0.0009;
    fruitGroup.position.y = 0.72 + Math.sin(now * 0.0035) * 0.10;
    if (fruitLight) fruitLight.intensity = 2.8 + Math.sin(now * 0.005) * 0.65;
  }
  crystals.forEach((c, i) => { c.rotation.y = now * 0.0005 + i; c.position.y = 0.82 + Math.sin(now*0.0018+i)*0.12; });
  particles.rotation.y = Math.sin(now * 0.00015) * 0.08;
  renderer.render(scene, camera);
}
function resize() {
  const w = Math.max(300, canvas.clientWidth);
  const h = Math.max(220, canvas.clientHeight);
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
const resizeObserver = new ResizeObserver(resize);
resizeObserver.observe(canvas);
resize();

function animate(now) {
  requestAnimationFrame(animate);
  if (!gameOver && now - lastTick >= getInterval()) {
    gameStep();
    lastTick = now;
  }
  const alpha = gameOver ? 1 : Math.min(1, (now - lastTick) / getInterval());
  renderScene(now, alpha);
}

resetGame();
requestAnimationFrame(animate);
</script>
</body>
</html>'''

components.html(GAME_HTML, height=990, scrolling=False)

st.markdown(
    "<div style='text-align:center;color:#91bcb7;font:10px Georgia,serif;letter-spacing:.13em;padding:0 0 8px;'>UMA PEQUENA AVENTURA EM UM JARDIM ENCANTADO</div>",
    unsafe_allow_html=True,
)
