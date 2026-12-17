
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Labirinto das Cobrinhas",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .stApp {
        background: #101827;
    }
    header, footer, #MainMenu {
        visibility: hidden;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="text-align:center;color:#42e879;">
    🐍 LABIRINTO DAS COBRINHAS
</h1>
<p style="text-align:center;color:#cbd5e1;">
    Coma as frutas, aumente sua cobrinha e conquiste a maior pontuação!
</p>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #101827;
    font-family: Arial, sans-serif;
    color: white;
}

.game-container {
    max-width: 850px;
    margin: auto;
    padding: 10px;
}

.dashboard {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    background: #1e293b;
    padding: 15px 20px;
    border-radius: 12px;
    margin-bottom: 12px;
}

.dashboard div {
    text-align: center;
}

.dashboard small {
    display: block;
    color: #94a3b8;
    font-size: 12px;
    margin-bottom: 5px;
}

.dashboard strong {
    color: #42e879;
    font-size: 25px;
}

.canvas-area {
    position: relative;
    width: 100%;
    background: #080e19;
    border: 3px solid #334155;
    border-radius: 12px;
    overflow: hidden;
}

canvas {
    display: block;
    width: 100%;
    height: auto;
    outline: none;
    touch-action: manipulation;
}

.overlay {
    position: absolute;
    inset: 0;
    background: rgba(3, 8, 18, 0.90);
    display: none;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    text-align: center;
    padding: 15px;
}

.overlay h2 {
    color: #ff5252;
    font-size: clamp(30px, 6vw, 48px);
    margin: 10px;
}

.overlay p {
    font-size: 22px;
    color: #facc15;
}

button {
    background: #16a34a;
    color: white;
    border: none;
    padding: 14px 28px;
    border-radius: 9px;
    font-size: 17px;
    font-weight: bold;
    cursor: pointer;
    margin: 8px;
}

button:hover {
    background: #15803d;
    transform: scale(1.03);
}

.controls {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 12px;
}

.controls span {
    background: #1e293b;
    padding: 10px 13px;
    border-radius: 8px;
    font-size: 13px;
    color: #e2e8f0;
}

.instructions {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    margin-top: 12px;
}
</style>
</head>

<body>

<div class="game-container">

    <div class="dashboard">
        <div>
            <small>🏆 PLACAR</small>
            <strong id="score">0</strong>
        </div>

        <div>
            <small>🍎 FRUTAS COMIDAS</small>
            <strong id="fruits">0</strong>
        </div>

        <div>
            <small>🐍 TAMANHO</small>
            <strong id="length">3</strong>
        </div>
    </div>

    <div class="canvas-area">

        <canvas id="game" width="800" height="560"
                tabindex="0"></canvas>

        <div class="overlay" id="gameOver">

            <h2>FIM DE JOGO!</h2>

            <p id="finalScore">Pontuação: 0</p>

            <button onclick="restartGame()">
                🔄 REINICIAR JOGO
            </button>

            <span style="color:#cbd5e1;">
                Pressione B para jogar novamente
            </span>

        </div>

    </div>

    <div class="controls">
        <span>⬆️⬇️⬅️➡️ Movimentar</span>
        <span>🅰️ A - Trocar cor</span>
        <span>🅱️ B - Reiniciar</span>
    </div>

    <div class="instructions">
        Clique na área do jogo para ativar os controles do teclado.
        Evite as paredes e não colida com seu próprio corpo!
    </div>

</div>

<script>

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const scoreElement = document.getElementById("score");
const fruitsElement = document.getElementById("fruits");
const lengthElement = document.getElementById("length");
const gameOverElement = document.getElementById("gameOver");
const finalScoreElement = document.getElementById("finalScore");

const CELL = 20;
const COLS = canvas.width / CELL;
const ROWS = canvas.height / CELL;

const snakeColors = [
    "#35e879",
    "#3498ff",
    "#ff55aa",
    "#ffad33",
    "#b56aff",
    "#22d3d3",
    "#f5df35"
];

const fruitColors = [
    "#ff4545",
    "#ff9f1c",
    "#ffe135",
    "#bd63ff",
    "#35c9ff",
    "#ff70ad",
    "#80df45"
];

let snake;
let direction;
let nextDirection;
let food;
let score;
let colorIndex;
let gameOver;
let gameLoop;
let fruitType;

// Cria posição aleatória para as frutas
function createFood() {

    let position;

    do {
        position = {
            x: Math.floor(Math.random() * COLS),
            y: Math.floor(Math.random() * ROWS)
        };

    } while (
        snake.some(part =>
            part.x === position.x &&
            part.y === position.y
        )
    );

    return {
        ...position,
        color: fruitColors[
            Math.floor(Math.random() * fruitColors.length)
        ],
        type: Math.floor(Math.random() * 4)
    };
}

// Reinicia a partida
function restartGame() {

    clearInterval(gameLoop);

    snake = [
        {x: 10, y: 14},
        {x: 9, y: 14},
        {x: 8, y: 14}
    ];

    direction = {x: 1, y: 0};
    nextDirection = {x: 1, y: 0};

    score = 0;
    colorIndex = 0;
    gameOver = false;

    food = createFood();

    gameOverElement.style.display = "none";

    updateDashboard();
    draw();

    gameLoop = setInterval(update, 120);

    canvas.focus();
}

// Atualiza placar
function updateDashboard() {

    scoreElement.textContent = score;
    fruitsElement.textContent = score;
    lengthElement.textContent = snake.length;

}

// Controle pelo teclado
document.addEventListener("keydown", function(event) {

    const key = event.key.toLowerCase();

    if (
        ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(event.key)
    ) {
        event.preventDefault();
    }

    if (key === "b") {
        restartGame();
        return;
    }

    if (key === "a" && !gameOver) {

        colorIndex =
            (colorIndex + 1) % snakeColors.length;

        draw();
        return;
    }

    if (gameOver) return;

    if (
        key === "arrowup" &&
        direction.y !== 1
    ) {
        nextDirection = {x: 0, y: -1};
    }

    else if (
        key === "arrowdown" &&
        direction.y !== -1
    ) {
        nextDirection = {x: 0, y: 1};
    }

    else if (
        key === "arrowleft" &&
        direction.x !== 1
    ) {
        nextDirection = {x: -1, y: 0};
    }

    else if (
        key === "arrowright" &&
        direction.x !== -1
    ) {
        nextDirection = {x: 1, y: 0};
    }

});

// Movimento e regras do jogo
function update() {

    if (gameOver) return;

    direction = {...nextDirection};

    const head = {
        x: snake[0].x + direction.x,
        y: snake[0].y + direction.y
    };

    // Verifica colisão com as paredes
    if (
        head.x < 0 ||
        head.x >= COLS ||
        head.y < 0 ||
        head.y >= ROWS
    ) {
        endGame();
        return;
    }

    const ateFood =
        head.x === food.x &&
        head.y === food.y;

    // Se não comer, a cauda sai da posição atual.
    // Assim, é permitido entrar na posição que a cauda
    // acabou de liberar.
    const bodyToCheck = ateFood
        ? snake
        : snake.slice(0, -1);

    // Verifica colisão com o próprio corpo
    if (
        bodyToCheck.some(part =>
            part.x === head.x &&
            part.y === head.y
        )
    ) {
        endGame();
        return;
    }

    snake.unshift(head);

    // Comer fruta
    if (ateFood) {

        score++;

        food = createFood();

        updateDashboard();

    } else {

        snake.pop();

    }

    draw();

}

// Encerramento
function endGame() {

    gameOver = true;

    clearInterval(gameLoop);

    finalScoreElement.textContent =
        "Pontuação final: " + score + " pontos";

    gameOverElement.style.display = "flex";

}

// Desenha o fundo
function drawBackground() {

    ctx.fillStyle = "#080e19";

    ctx.fillRect(
        0, 0, canvas.width, canvas.height
    );

    ctx.strokeStyle = "#172438";
    ctx.lineWidth = 1;

    for (let x = 0; x <= canvas.width; x += CELL) {

        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, canvas.height);
        ctx.stroke();

    }

    for (let y = 0; y <= canvas.height; y += CELL) {

        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(canvas.width, y);
        ctx.stroke();

    }

}

// Desenha uma fruta
function drawFood() {

    const x = food.x * CELL + CELL / 2;
    const y = food.y * CELL + CELL / 2;

    ctx.save();

    ctx.fillStyle = food.color;
    ctx.strokeStyle = food.color;

    if (food.type === 0) {

        // Fruta redonda
        ctx.beginPath();
        ctx.arc(x, y, 8, 0, Math.PI * 2);
        ctx.fill();

    }

    else if (food.type === 1) {

        // Fruta quadrada
        ctx.beginPath();
        ctx.roundRect(x - 8, y - 8, 16, 16, 4);
        ctx.fill();

    }

    else if (food.type === 2) {

        // Fruta triangular
        ctx.beginPath();
        ctx.moveTo(x, y - 10);
        ctx.lineTo(x + 10, y + 8);
        ctx.lineTo(x - 10, y + 8);
        ctx.closePath();
        ctx.fill();

    }

    else {

        // Fruta em formato de diamante
        ctx.beginPath();
        ctx.moveTo(x, y - 10);
        ctx.lineTo(x + 9, y);
        ctx.lineTo(x, y + 10);
        ctx.lineTo(x - 9, y);
        ctx.closePath();
        ctx.fill();

    }

    // Folha
    ctx.strokeStyle = "#45ed72";
    ctx.lineWidth = 3;

    ctx.beginPath();
    ctx.moveTo(x, y - 7);
    ctx.lineTo(x + 5, y - 12);
    ctx.stroke();

    ctx.restore();

}

// Desenha a cobrinha
function drawSnake() {

    const color = snakeColors[colorIndex];

    snake.forEach((part, index) => {

        const x = part.x * CELL;
        const y = part.y * CELL;

        ctx.fillStyle = color;

        ctx.beginPath();

        ctx.roundRect(
            x + 2,
            y + 2,
            CELL - 4,
            CELL - 4,
            6
        );

        ctx.fill();

        // Brilho na cabeça
        if (index === 0) {

            ctx.fillStyle = "#ffffff";

            let eye1 = {x: x + 7, y: y + 7};
            let eye2 = {x: x + 14, y: y + 7};

            if (direction.x === 1) {
                eye1 = {x: x + 14, y: y + 6};
                eye2 = {x: x + 14, y: y + 14};
            }

            else if (direction.x === -1) {
                eye1 = {x: x + 6, y: y + 6};
                eye2 = {x: x + 6, y: y + 14};
            }

            else if (direction.y === 1) {
                eye1 = {x: x + 6, y: y + 14};
                eye2 = {x: x + 14, y: y + 14};
            }

            ctx.beginPath();
            ctx.arc(eye1.x, eye1.y, 2, 0, Math.PI * 2);
            ctx.arc(eye2.x, eye2.y, 2, 0, Math.PI * 2);
            ctx.fill();

        }

    });

}

// Renderização geral
function draw() {

    drawBackground();
    drawFood();
    drawSnake();

}

// Inicializa o jogo
restartGame();

</script>

</body>
</html>
"""

components.html(
    html,
    height=690,
    scrolling=False
)

st.markdown("""
<p style="text-align:center;color:#64748b;font-size:12px;">
    LABIRINTO DAS COBRINHAS | Desenvolvido em Python + JavaScript
</p>
""", unsafe_allow_html=True)
