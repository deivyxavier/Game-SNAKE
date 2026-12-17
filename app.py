import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Snake Neon | Arcade",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      html, body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at 50% 0%, #101935 0%, #070b19 65%, #04060e 100%);
      }
      [data-testid="stHeader"], footer, #MainMenu { visibility: hidden; }
      .block-container { max-width: 900px; padding: 0.5rem 1rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style="text-align:center; padding: 4px 0 8px;">
      <div style="letter-spacing:.35em; text-transform:uppercase; font: 11px monospace; color:#00f5d4;">
        modo arcade • edição neon
      </div>
      <h1 style="margin:4px 0 0; color:#ffffff; font: 800 clamp(26px,4vw,40px) sans-serif; text-shadow:0 0 18px #00f5d488;">
        SNAKE NEON
      </h1>
    </div>
    """,
    unsafe_allow_html=True,
)

GAME_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<style>
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    background: transparent;
    color: #e2e8f0;
    font-family: 'Segoe UI', Roboto, Arial, sans-serif;
    overflow: hidden;
    user-select: none;
    -webkit-user-select: none;
  }
  .wrapper {
    max-width: 720px;
    margin: 0 auto;
    padding: 8px;
  }
  .panel {
    background: rgba(13, 20, 42, 0.92);
    border: 1px solid rgba(0, 245, 212, 0.35);
    border-radius: 16px;
    padding: 14px;
    box-shadow: 0 0 30px rgba(0, 245, 212, 0.12);
  }
  .hud {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin-bottom: 12px;
  }
  .hud-box {
    background: #090e21;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
    padding: 8px;
    text-align: center;
  }
  .hud-box span {
    display: block;
    font-size: 10px;
    letter-spacing: 0.15em;
    color: #94a3b8;
    margin-bottom: 3px;
  }
  .hud-box strong {
    font-size: 22px;
    color: #00f5d4;
    text-shadow: 0 0 10px rgba(0, 245, 212, 0.5);
  }
  .board-container {
    position: relative;
    width: 100%;
    aspect-ratio: 4 / 3;
    background: #060914;
    border-radius: 12px;
    border: 1px solid rgba(0, 245, 212, 0.4);
    overflow: hidden;
  }
  canvas {
    display: block;
    width: 100%;
    height: 100%;
    outline: none;
    touch-action: none;
  }
  .overlay {
    position: absolute;
    inset: 0;
    background: rgba(6, 9, 20, 0.88);
    backdrop-filter: blur(4px);
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 20px;
  }
  .overlay h2 {
    margin: 0 0 8px;
    font-size: 34px;
    color: #ff2a85;
    text-shadow: 0 0 16px rgba(255, 42, 133, 0.7);
  }
  .overlay p {
    margin: 0 0 18px;
    font-size: 16px;
    color: #cbd5e1;
  }
  .controls {
    display: flex;
    justify-content: center;
    gap: 10px;
    margin-top: 12px;
    flex-wrap: wrap;
  }
  button {
    background: #131d3b;
    color: #fff;
    border: 1px solid rgba(0, 245, 212, 0.5);
    padding: 10px 16px;
    border-radius: 8px;
    font-weight: 700;
    font-size: 12px;
    letter-spacing: 0.06em;
    cursor: pointer;
    transition: 0.15s;
  }
  button:hover {
    background: #1b2a54;
  }
  button.primary {
    background: #00f5d4;
    color: #060914;
    border: none;
  }
  button.primary:hover {
    background: #33ffdf;
  }
  .dpad {
    display: none;
    justify-content: center;
    margin-top: 12px;
  }
  .dpad-grid {
    display: grid;
    grid-template-columns: repeat(3, 52px);
    grid-template-rows: repeat(2, 48px);
    gap: 6px;
  }
  .dpad-grid button {
    font-size: 18px;
    padding: 0;
  }
  .btn-up { grid-column: 2; grid-row: 1; }
  .btn-left { grid-column: 1; grid-row: 2; }
  .btn-down { grid-column: 2; grid-row: 2; }
  .btn-right { grid-column: 3; grid-row: 2; }
  .footer-hint {
    text-align: center;
    font-size: 11px;
    color: #64748b;
    margin-top: 10px;
  }
  @media (max-width: 680px) {
    .dpad { display: flex; }
  }
</style>
</head>
<body>
<div class="wrapper">
  <div class="panel">
    <div class="hud">
      <div class="hud-box"><span>PONTOS</span><strong id="score">0</strong></div>
      <div class="hud-box"><span>RECORDE</span><strong id="best">0</strong></div>
      <div class="hud-box"><span>VELOCIDADE</span><strong id="speed">1.0x</strong></div>
    </div>

    <div class="board-container">
      <canvas id="gameCanvas" tabindex="0"></canvas>
      <div class="overlay" id="overlay">
        <h2 id="overlayTitle">FIM DE JOGO</h2>
        <p id="overlayText">Você fez 0 pontos.</p>
        <button class="primary" id="overlayBtn">JOGAR NOVAMENTE</button>
      </div>
    </div>

    <div class="controls">
      <button id="themeBtn">MUDAR TEMA NEON</button>
      <button id="pauseBtn">PAUSAR (ESPAÇO)</button>
      <button class="primary" id="restartBtn">REINICIAR (R)</button>
    </div>

    <div class="dpad">
      <div class="dpad-grid">
        <button class="btn-up" id="up">▲</button>
        <button class="btn-left" id="left">◀</button>
        <button class="btn-down" id="down">▼</button>
        <button class="btn-right" id="right">▶</button>
      </div>
    </div>

    <div class="footer-hint">
      SETAS ou WASD para mover • ESPAÇO para pausar • R para reiniciar • Deslize o dedo no celular
    </div>
  </div>
</div>

<script>
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const COLS = 24;
const ROWS = 18;
let cellSize = 25;

const THEMES = [
  { snake: "#00f5d4", head: "#ffffff", food: "#ff2a85", grid: "#0d142c" },
  { snake: "#a855f7", head: "#f3e8ff", food: "#facc15", grid: "#160d29" },
  { snake: "#38bdf8", head: "#e0f2fe", food: "#fb7185", grid: "#0a1929" },
  { snake: "#4ade80", head: "#dcfce7", food: "#f97316", grid: "#091f14" }
];
let themeIdx = 0;

let snake = [];
let dir = { x: 1, y: 0 };
let nextDir = { x: 1, y: 0 };
let food = { x: 10, y: 10 };
let particles = [];
let score = 0;
let best = Number(localStorage.getItem("snake_neon_best") || 0);
let gameOver = false;
let paused = false;
let lastTime = 0;
let touchStart = null;

document.getElementById("best").textContent = best;

function resizeCanvas() {
  const rect = canvas.parentElement.getBoundingClientRect();
  canvas.width = rect.width;
  canvas.height = rect.height;
  cellSize = Math.min(canvas.width / COLS, canvas.height / ROWS);
}
window.addEventListener("resize", resizeCanvas);
resizeCanvas();

function getStepInterval() {
  return Math.max(55, 135 - score * 2.5);
}

function updateHUD() {
  document.getElementById("score").textContent = score;
  if (score > best) {
    best = score;
    localStorage.setItem("snake_neon_best", best);
  }
  document.getElementById("best").textContent = best;
  const mult = (135 / getStepInterval()).toFixed(1);
  document.getElementById("speed").textContent = mult + "x";
}

function spawnFood() {
  let pos;
  do {
    pos = {
      x: Math.floor(Math.random() * COLS),
      y: Math.floor(Math.random() * ROWS)
    };
  } while (snake.some(seg => seg.x === pos.x && seg.y === pos.y));
  food = pos;
}

function createBurst(gx, gy, color) {
  const cx = (gx + 0.5) * cellSize;
  const cy = (gy + 0.5) * cellSize;
  for (let i = 0; i < 14; i++) {
    const angle = Math.random() * Math.PI * 2;
    const speed = 1 + Math.random() * 3.5;
    particles.push({
      x: cx,
      y: cy,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      life: 1.0,
      color: color
    });
  }
}

function resetGame() {
  snake = [
    { x: 6, y: 9 },
    { x: 5, y: 9 },
    { x: 4, y: 9 }
  ];
  dir = { x: 1, y: 0 };
  nextDir = { x: 1, y: 0 };
  score = 0;
  gameOver = false;
  paused = false;
  particles = [];
  document.getElementById("overlay").style.display = "none";
  document.getElementById("pauseBtn").textContent = "PAUSAR (ESPAÇO)";
  spawnFood();
  updateHUD();
  canvas.focus();
}

function triggerGameOver() {
  gameOver = true;
  document.getElementById("overlayTitle").textContent = "FIM DE JOGO";
  document.getElementById("overlayText").textContent = "Pontuação final: " + score + " pontos";
  document.getElementById("overlay").style.display = "flex";
}

function setDirection(nx, ny) {
  if (gameOver || paused) return;
  if (nx === -dir.x && ny === -dir.y) return;
  nextDir = { x: nx, y: ny };
}

function togglePause() {
  if (gameOver) return;
  paused = !paused;
  document.getElementById("pauseBtn").textContent = paused ? "CONTINUAR (ESPAÇO)" : "PAUSAR (ESPAÇO)";
}

function step() {
  if (gameOver || paused) return;
  dir = { ...nextDir };
  const head = { x: snake[0].x + dir.x, y: snake[0].y + dir.y };

  if (head.x < 0 || head.x >= COLS || head.y < 0 || head.y >= ROWS) {
    triggerGameOver();
    return;
  }

  const ate = head.x === food.x && head.y === food.y;
  const checkBody = ate ? snake : snake.slice(0, -1);
  if (checkBody.some(s => s.x === head.x && s.y === head.y)) {
    triggerGameOver();
    return;
  }

  snake.unshift(head);
  if (ate) {
    score += 1;
    createBurst(food.x, food.y, THEMES[themeIdx].food);
    spawnFood();
    updateHUD();
  } else {
    snake.pop();
  }
}

function draw() {
  const theme = THEMES[themeIdx];
  ctx.fillStyle = "#060914";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Grade sutil
  ctx.strokeStyle = theme.grid;
  ctx.lineWidth = 1;
  for (let x = 0; x <= COLS; x++) {
    ctx.beginPath();
    ctx.moveTo(x * cellSize, 0);
    ctx.lineTo(x * cellSize, ROWS * cellSize);
    ctx.stroke();
  }
  for (let y = 0; y <= ROWS; y++) {
    ctx.beginPath();
    ctx.moveTo(0, y * cellSize);
    ctx.lineTo(COLS * cellSize, y * cellSize);
    ctx.stroke();
  }

// Comida pulsante
const pulse = Math.sin(performance.now() * 0.008) * 2.5;
ctx.save();
ctx.shadowBlur = 16;
ctx.shadowColor = theme.food;
ctx.fillStyle = theme.food;
ctx.beginPath();
ctx.arc(
(food.x + 0.5) * cellSize,
(food.y + 0.5) * cellSize,
Math.max(4, cellSize * 0.34 + pulse * 0.3),
0,
Math.PI * 2
);
ctx.fill();
ctx.restore();
// Cobra
snake.forEach((seg, index) => {
const isHead = index === 0;
const pad = isHead ? 1.5 : 2.5;
ctx.save();
ctx.shadowBlur = isHead ? 16 : 8;
ctx.shadowColor = theme.snake;
ctx.fillStyle = isHead ? theme.head : theme.snake;
ctx.beginPath();
ctx.roundRect(
seg.x * cellSize + pad,
seg.y * cellSize + pad,
cellSize - pad * 2,
cellSize - pad * 2,
isHead ? 7 : 5
);
ctx.fill();
ctx.restore();
});
// Partículas
for (let i = particles.length - 1; i >= 0; i--) {
const p = particles[i];
p.x += p.vx;
p.y += p.vy;
p.life -= 0.035;
if (p.life <= 0) {
particles.splice(i, 1);
continue;
}
ctx.globalAlpha = p.life;
ctx.fillStyle = p.color;
ctx.beginPath();
ctx.arc(p.x, p.y, 3, 0, Math.PI * 2);
ctx.fill();
}
ctx.globalAlpha = 1;
if (paused && !gameOver) {
ctx.fillStyle = "rgba(6, 9, 20, 0.65)";
ctx.fillRect(0, 0, canvas.width, canvas.height);
ctx.fillStyle = "#00f5d4";
ctx.font = "bold 28px sans-serif";
ctx.textAlign = "center";
ctx.fillText("JOGO PAUSADO", canvas.width / 2, canvas.height / 2);
}
}
function loop(timestamp) {
requestAnimationFrame(loop);
if (timestamp - lastTime >= getStepInterval()) {
step();
lastTime = timestamp;
}
draw();
}
window.addEventListener("keydown", e => {
const k = e.key.toLowerCase();
if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(k)) {
e.preventDefault();
}
if (k === " ") togglePause();
if (k === "r") resetGame();
if (k === "arrowup" || k === "w") setDirection(0, -1);
if (k === "arrowdown" || k === "s") setDirection(0, 1);
if (k === "arrowleft" || k === "a") setDirection(-1, 0);
if (k === "arrowright" || k === "d") setDirection(1, 0);
});
canvas.addEventListener("pointerdown", e => {
canvas.focus();
if (e.pointerType === "touch") {
touchStart = { x: e.clientX, y: e.clientY };
}
});
canvas.addEventListener("pointerup", e => {
if (e.pointerType !== "touch" || !touchStart) return;
const dx = e.clientX - touchStart.x;
const dy = e.clientY - touchStart.y;
touchStart = null;
if (Math.max(Math.abs(dx), Math.abs(dy)) < 18) return;
if (Math.abs(dx) > Math.abs(dy)) {
setDirection(dx > 0 ? 1 : -1, 0);
} else {
setDirection(0, dy > 0 ? 1 : -1);
}
});
document.getElementById("up").addEventListener("pointerdown", e => { e.preventDefault(); setDirection(0, -1); });
document.getElementById("down").addEventListener("pointerdown", e => { e.preventDefault(); setDirection(0, 1); });
document.getElementById("left").addEventListener("pointerdown", e => { e.preventDefault(); setDirection(-1, 0); });
document.getElementById("right").addEventListener("pointerdown", e => { e.preventDefault(); setDirection(1, 0); });
document.getElementById("restartBtn").addEventListener("click", resetGame);
document.getElementById("overlayBtn").addEventListener("click", resetGame);
document.getElementById("pauseBtn").addEventListener("click", togglePause);
document.getElementById("themeBtn").addEventListener("click", () => {
themeIdx = (themeIdx + 1) % THEMES.length;
canvas.focus();
});
resetGame();
requestAnimationFrame(loop);


"""
components.html(GAME_HTML, height=760, scrolling=False)
