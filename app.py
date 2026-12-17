
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Snake 3D - Labirinto das Cobrinhas",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
.stApp {
    background: #080e1c;
}
header, footer, #MainMenu {
    visibility: hidden;
}
.block-container {
    padding-top: 0.5rem;
    padding-bottom: 0;
    max-width: 1100px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="text-align:center;color:#42f59b;">
🐍 SNAKE 3D
</h1>
<p style="text-align:center;color:#aabbd2;">
Labirinto das Cobrinhas • Edição Mobile
</p>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport"
 content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #080e1c;
    font-family: Arial, sans-serif;
    color: white;
    overflow-x: hidden;
    user-select: none;
    -webkit-user-select: none;
}

.game {
    width: 100%;
    max-width: 900px;
    margin: auto;
    padding: 8px;
}

.header {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-bottom: 10px;
}

.stat {
    background: linear-gradient(145deg,#24334e,#111c30);
    border: 1px solid #344966;
    border-radius: 12px;
    padding: 10px 4px;
    text-align: center;
    box-shadow: 0 5px 12px #0007;
}

.stat small {
    color: #aabbd2;
    display: block;
    font-size: 11px;
    margin-bottom: 5px;
}

.stat strong {
    color: #43f59b;
    font-size: 23px;
    text-shadow: 0 0 12px #43f59966;
}

.arena {
    position: relative;
    width: 100%;
    overflow: hidden;
    border-radius: 15px;
    border: 2px solid #49617d;
    box-shadow:
        0 0 20px #19e98b22,
        0 10px 30px #0009;
    background: #101c2e;
}

canvas {
    display: block;
    width: 100%;
    height: auto;
    touch-action: none;
    cursor: crosshair;
}

.overlay {
    position: absolute;
    inset: 0;
    display: none;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    background: #030817eF;
    text-align: center;
    padding: 12px;
}

.overlay h2 {
    color: #ff5474;
    font-size: clamp(30px,7vw,55px);
    margin: 8px;
    text-shadow: 0 0 20px #ff547488;
}

.overlay p {
    color: #ffe15a;
    font-size: 23px;
}

button {
    border: none;
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 13px 20px;
    background: linear-gradient(145deg,#24d878,#087a42);
    box-shadow: 0 5px 0 #07552f, 0 8px 15px #0008;
    cursor: pointer;
    font-size: 15px;
    touch-action: manipulation;
}

button:active {
    transform: translateY(3px);
    box-shadow: 0 2px 0 #07552f;
}

.actions {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
    margin: 15px 0;
}

.actions button {
    background: linear-gradient(145deg,#334c70,#172740);
    box-shadow: 0 4px 0 #0c182a;
}

.mobile-controls {
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 14px auto;
}

.pad {
    display: grid;
    grid-template-columns: 55px 55px 55px;
    grid-template-rows: 48px 48px 48px;
    gap: 5px;
}

.pad button {
    padding: 0;
    font-size: 22px;
    border-radius: 12px;
    background: linear-gradient(145deg,#385b80,#192b45);
    box-shadow: 0 4px 0 #0a1727;
}

.up {grid-column:2;grid-row:1;}
.left {grid-column:1;grid-row:2;}
.down {grid-column:2;grid-row:2;}
.right {grid-column:3;grid-row:2;}

.instructions {
    text-align: center;
    color: #91a6c0;
    font-size: 12px;
    line-height: 1.8;
    padding-bottom: 15px;
}

@media (min-width:700px) {
    .mobile-controls {
        display: none;
    }
}
</style>
</head>

<body>

<div class="game">

    <div class="header">

        <div class="stat">
            <small>🏆 PONTUAÇÃO</small>
            <strong id="score">0</strong>
        </div>

        <div class="stat">
            <small>🍎 FRUTAS</small>
            <strong id="fruits">0</strong>
        </div>

        <div class="stat">
            <small>⚡ VELOCIDADE</small>
            <strong id="speed">1x</strong>
        </div>

    </div>

    <div class="arena">

        <canvas id="game" width="800" height="560"></canvas>

        <div class="overlay" id="gameOver">
            <h2>FIM DE JOGO!</h2>
            <p id="finalScore">Pontuação: 0</p>
            <button onclick="restartGame()">
                🔄 JOGAR NOVAMENTE
            </button>
            <p style="font-size:13px;color:#b6c5d8;">
                Pressione B para reiniciar
            </p>
        </div>

    </div>

    <div class="actions">
        <button onclick="changeColor()">🎨 TROCAR COR</button>
        <button onclick="restartGame()">🔄 REINICIAR</button>
    </div>

    <div class="mobile-controls">
        <div class="pad">
            <button class="up" onclick="setDirection(0,-1)">⬆️</button>
            <button class="left" onclick="setDirection(-1,0)">⬅️</button>
            <button class="down" onclick="setDirection(0,1)">⬇️</button>
            <button class="right" onclick="setDirection(1,0)">➡️</button>
        </div>
    </div>

    <div class="instructions">
        🖱️ COMPUTADOR: movimente o mouse sobre o tabuleiro para guiar a cobra.<br>
        📱 CELULAR: deslize o dedo sobre o jogo ou utilize os controles direcionais.<br>
        ⌨️ TECLADO: setas para movimentar • A para mudar cor • B para reiniciar.<br>
        🐍 Coma as frutas, cresça e tente sobreviver!
    </div>

</div>

<script>

// ==========================================
// CONFIGURAÇÕES
// ==========================================

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const CELL = 20;
const COLS = 40;
const ROWS = 28;

const COLORS = [
    "#35e879",
    "#3498ff",
    "#ff55aa",
    "#ffad33",
    "#b56aff",
    "#22d3d3",
    "#f5df35"
];

const FRUITS = [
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
let gameOver = false;
let timer = null;
let lastDirectionTime = 0;

let touchStart = null;
let pointerTarget = null;


// ==========================================
// INICIALIZAÇÃO
// ==========================================

function restartGame() {

    clearTimeout(timer);

    snake = [
        {x:10,y:14},
        {x:9,y:14},
        {x:8,y:14}
    ];

    direction = {x:1,y:0};
    nextDirection = {x:1,y:0};

    score = 0;
    colorIndex = 0;
    gameOver = false;

    pointerTarget = null;

    food = createFood();

    document.getElementById("gameOver").style.display = "none";

    updateDashboard();
    draw();

    lastDirectionTime = performance.now();

    scheduleUpdate();

    canvas.focus();
}


// ==========================================
// VELOCIDADE PROGRESSIVA
// ==========================================

function getSpeed() {

    // A cada fruta a cobra ganha velocidade.
    // Limite mínimo para manter o jogo jogável.

    return Math.max(
        48,
        135 - (snake.length - 3) * 2.3
    );

}

function updateSpeedDisplay() {

    const multiplier = (135 / getSpeed()).toFixed(1);

    document.getElementById("speed").textContent =
        multiplier + "x";

}


// ==========================================
// FRUTAS
// ==========================================

function createFood() {

    let position;

    do {

        position = {
            x:Math.floor(Math.random()*COLS),
            y:Math.floor(Math.random()*ROWS)
        };

    } while (
        snake.some(p =>
            p.x === position.x &&
            p.y === position.y
        )
    );

    return {
        ...position,
        color:FRUITS[
            Math.floor(Math.random()*FRUITS.length)
        ],
        type:Math.floor(Math.random()*4)
    };

}


// ==========================================
// PLACAR
// ==========================================

function updateDashboard() {

    document.getElementById("score").textContent = score;
    document.getElementById("fruits").textContent = score;

    updateSpeedDisplay();

}


// ==========================================
// DIREÇÃO
// ==========================================

function setDirection(x,y) {

    if (gameOver) return;

    // Impede a cobra de voltar sobre si mesma.

    if (x === -direction.x && y === -direction.y) {
        return;
    }

    nextDirection = {x,y};

}


// ==========================================
// CONTROLE PELO MOUSE
// ==========================================

canvas.addEventListener("pointermove", function(event) {

    if (event.pointerType !== "mouse" || gameOver) return;

    const rect = canvas.getBoundingClientRect();

    const mouseX =
        (event.clientX - rect.left) / rect.width * canvas.width;

    const mouseY =
        (event.clientY - rect.top) / rect.height * canvas.height;

    pointerTarget = {
        x:Math.floor(mouseX / CELL),
        y:Math.floor(mouseY / CELL)
    };

    followPointer();

});

function followPointer() {

    if (!pointerTarget || gameOver) return;

    const head = snake[0];

    const dx = pointerTarget.x - head.x;
    const dy = pointerTarget.y - head.y;

    // Escolhe o eixo com maior distância.
    // Nunca permite inversão direta da direção.

    if (Math.abs(dx) > Math.abs(dy)) {

        if (dx > 0 && direction.x !== -1) {
            setDirection(1,0);
        }

        else if (dx < 0 && direction.x !== 1) {
            setDirection(-1,0);
        }

    } else {

        if (dy > 0 && direction.y !== -1) {
            setDirection(0,1);
        }

        else if (dy < 0 && direction.y !== 1) {
            setDirection(0,-1);
        }

    }

}


// ==========================================
// TOUCH PARA CELULAR
// ==========================================

canvas.addEventListener("pointerdown", function(event) {

    if (event.pointerType === "touch") {

        touchStart = {
            x:event.clientX,
            y:event.clientY
        };

    }

});

canvas.addEventListener("pointerup", function(event) {

    if (!touchStart || event.pointerType !== "touch") return;

    const dx = event.clientX - touchStart.x;
    const dy = event.clientY - touchStart.y;

    const threshold = 18;

    if (
        Math.abs(dx) < threshold &&
        Math.abs(dy) < threshold
    ) {
        touchStart = null;
        return;
    }

    if (Math.abs(dx) > Math.abs(dy)) {

        setDirection(dx > 0 ? 1 : -1,0);

    } else {

        setDirection(0,dy > 0 ? 1 : -1);

    }

    touchStart = null;

});

canvas.addEventListener("pointercancel", function() {
    touchStart = null;
});


// ==========================================
// TECLADO
// ==========================================

document.addEventListener("keydown",function(event) {

    const key = event.key.toLowerCase();

    if ([
        "ArrowUp",
        "ArrowDown",
        "ArrowLeft",
        "ArrowRight"
    ].includes(event.key)) {

        event.preventDefault();

    }

    if (key === "b") {
        restartGame();
        return;
    }

    if (key === "a") {
        changeColor();
        return;
    }

    if (key === "arrowup") setDirection(0,-1);
    if (key === "arrowdown") setDirection(0,1);
    if (key === "arrowleft") setDirection(-1,0);
    if (key === "arrowright") setDirection(1,0);

});


// ==========================================
// MUDAR COR
// ==========================================

function changeColor() {

    if (gameOver) return;

    colorIndex = (colorIndex + 1) % COLORS.length;

    draw();

}


// ==========================================
// MOTOR DO JOGO
// ==========================================

function scheduleUpdate() {

    if (gameOver) return;

    timer = setTimeout(() => {

        update();

        if (!gameOver) {
            scheduleUpdate();
        }

    }, getSpeed());

}


function update() {

    if (gameOver) return;

    followPointer();

    direction = {...nextDirection};

    const head = {
        x:snake[0].x + direction.x,
        y:snake[0].y + direction.y
    };

    // Colisão com paredes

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

    const body = ateFood
        ? snake
        : snake.slice(0,-1);

    // Colisão com o próprio corpo

    if (body.some(part =>
        part.x === head.x &&
        part.y === head.y
    )) {

        endGame();
        return;

    }

    snake.unshift(head);

    if (ateFood) {

        score++;

        food = createFood();

        updateDashboard();

    } else {

        snake.pop();

    }

    draw();

}


// ==========================================
// FINAL DE JOGO
// ==========================================

function endGame() {

    gameOver = true;

    clearTimeout(timer);

    document.getElementById("finalScore").textContent =
        "Você conquistou " + score + " pontos!";

    document.getElementById("gameOver").style.display = "flex";

}


// ==========================================
// CENÁRIO 3D
// ==========================================

function drawBackground() {

    const gradient = ctx.createLinearGradient(
        0,0,canvas.width,canvas.height
    );

    gradient.addColorStop(0,"#142b43");
    gradient.addColorStop(1,"#07111e");

    ctx.fillStyle = gradient;

    ctx.fillRect(0,0,canvas.width,canvas.height);

    // Grade com profundidade

    for (let y=0; y<ROWS; y++) {

        for (let x=0; x<COLS; x++) {

            ctx.fillStyle =
                (x+y)%2 === 0
                ? "#172b40"
                : "#14263a";

            ctx.fillRect(
                x*CELL,
                y*CELL,
                CELL,
                CELL
            );

        }

    }

    // Linhas luminosas

    ctx.strokeStyle = "#45617b44";
    ctx.lineWidth = 1;

    for (let x=0; x<=canvas.width; x+=CELL) {

        ctx.beginPath();
        ctx.moveTo(x,0);
        ctx.lineTo(x,canvas.height);
        ctx.stroke();

    }

    for (let y=0; y<=canvas.height; y+=CELL) {

        ctx.beginPath();
        ctx.moveTo(0,y);
        ctx.lineTo(canvas.width,y);
        ctx.stroke();

    }

    // Borda elevada

    ctx.strokeStyle = "#4c789a";
    ctx.lineWidth = 4;

    ctx.strokeRect(2,2,canvas.width-4,canvas.height-4);

}


// ==========================================
// FRUTA COM EFEITO 3D
// ==========================================

function drawFood() {

    const x = food.x*CELL + CELL/2;
    const y = food.y*CELL + CELL/2;

    ctx.save();

    // Sombra

    ctx.shadowColor = food.color;
    ctx.shadowBlur = 16;

    const gradient = ctx.createRadialGradient(
        x-4,y-5,1,
        x,y,12
    );

    gradient.addColorStop(0,"#ffffff");
    gradient.addColorStop(0.25,food.color);
    gradient.addColorStop(1,"#451b48");

    ctx.fillStyle = gradient;

    if (food.type === 0) {

        ctx.beginPath();
        ctx.arc(x,y,8,0,Math.PI*2);
        ctx.fill();

    }

    else if (food.type === 1) {

        ctx.beginPath();
        ctx.roundRect(x-8,y-8,16,16,5);
        ctx.fill();

    }

    else if (food.type === 2) {

        ctx.beginPath();
        ctx.moveTo(x,y-10);
        ctx.lineTo(x+10,y+8);
        ctx.lineTo(x-10,y+8);
        ctx.closePath();
        ctx.fill();

    }

    else {

        ctx.beginPath();
        ctx.moveTo(x,y-10);
        ctx.lineTo(x+10,y);
        ctx.lineTo(x,y+10);
        ctx.lineTo(x-10,y);
        ctx.closePath();
        ctx.fill();

    }

    ctx.shadowBlur = 0;

    // Folha

    ctx.strokeStyle = "#5afc82";
    ctx.lineWidth = 3;

    ctx.beginPath();
    ctx.moveTo(x,y-7);
    ctx.quadraticCurveTo(x+2,y-14,x+7,y-12);
    ctx.stroke();

    ctx.restore();

}


// ==========================================
// CORPO 3D DA COBRINHA
// ==========================================

function drawSnake() {

    const baseColor = COLORS[colorIndex];

    snake.forEach((part,index) => {

        const x = part.x*CELL;
        const y = part.y*CELL;

        // Sombra projetada

        ctx.fillStyle = "#0009";

        ctx.beginPath();
        ctx.roundRect(
            x+3,y+5,CELL-3,CELL-3,7
        );
        ctx.fill();

        // Gradiente de volume

        const gradient = ctx.createLinearGradient(
            x,y,x+CELL,y+CELL
        );

        gradient.addColorStop(0,"#ffffff");
        gradient.addColorStop(0.15,baseColor);
        gradient.addColorStop(0.7,baseColor);
        gradient.addColorStop(1,"#07101b");

        ctx.fillStyle = gradient;

        ctx.beginPath();

        ctx.roundRect(
            x+2,
            y+2,
            CELL-5,
            CELL-5,
            7
        );

        ctx.fill();

        // Brilho superior

        ctx.strokeStyle = "#ffffff66";
        ctx.lineWidth = 1.5;

        ctx.beginPath();

        ctx.moveTo(x+6,y+4);
        ctx.lineTo(x+12,y+4);

        ctx.stroke();

        // Detalhes da cabeça

        if (index === 0) {

            drawEyes(x,y);

            drawBow(x,y);

        }

    });

}


// ==========================================
// OLHOS
// ==========================================

function drawEyes(x,y) {

    let eyes;

    if (direction.x === 1) {

        eyes = [
            [x+14,y+6],
            [x+14,y+13]
        ];

    }

    else if (direction.x === -1) {

        eyes = [
            [x+6,y+6],
            [x+6,y+13]
        ];

    }

    else if (direction.y === 1) {

        eyes = [
            [x+6,y+14],
            [x+13,y+14]
        ];

    }

    else {

        eyes = [
            [x+6,y+6],
            [x+13,y+6]
        ];

    }

    eyes.forEach(eye => {

        ctx.fillStyle = "#ffffff";

        ctx.beginPath();
        ctx.arc(eye[0],eye[1],2.6,0,Math.PI*2);
        ctx.fill();

        ctx.fillStyle = "#172033";

        ctx.beginPath();
        ctx.arc(eye[0]+0.5,eye[1]+0.5,1.1,0,Math.PI*2);
        ctx.fill();

    });

}


// ==========================================
// LACINHO NA CABEÇA
// ==========================================

function drawBow(x,y) {

    ctx.save();

    // Laço posicionado na parte superior da cabeça

    let bx = x+10;
    let by = y+3;

    if (direction.y === -1) {
        bx = x+10;
        by = y+8;
    }

    if (direction.y === 1) {
        bx = x+10;
        by = y+1;
    }

    if (direction.x === 1) {
        bx = x+9;
        by = y+3;
    }

    if (direction.x === -1) {
        bx = x+11;
        by = y+3;
    }

    ctx.translate(bx,by);
    ctx.rotate(-0.15);

    // Sombra do lacinho

    ctx.shadowColor = "#ff3999";
    ctx.shadowBlur = 8;

    // Laço esquerdo

    const leftGradient = ctx.createLinearGradient(
        -9,-5,-2,5
    );

    leftGradient.addColorStop(0,"#ffb1d6");
    leftGradient.addColorStop(1,"#ff268b");

    ctx.fillStyle = leftGradient;

    ctx.beginPath();
    ctx.moveTo(-2,0);
    ctx.bezierCurveTo(-10,-10,-13,-4,-11,1);
    ctx.bezierCurveTo(-9,7,-5,5,-2,1);
    ctx.closePath();
    ctx.fill();

    // Laço direito

    const rightGradient = ctx.createLinearGradient(
        2,-5,10,5
    );

    rightGradient.addColorStop(0,"#ffb1d6");
    rightGradient.addColorStop(1,"#ec1680");

    ctx.fillStyle = rightGradient;

    ctx.beginPath();
    ctx.moveTo(2,0);
    ctx.bezierCurveTo(10,-10,13,-4,11,1);
    ctx.bezierCurveTo(9,7,5,5,2,1);
    ctx.closePath();
    ctx.fill();

    // Nó central

    ctx.fillStyle = "#ffe5f1";

    ctx.beginPath();
    ctx.arc(0,0,3.2,0,Math.PI*2);
    ctx.fill();

    // Brilho do nó

    ctx.fillStyle = "#ffffff";

    ctx.beginPath();
    ctx.arc(-1,-1,1.1,0,Math.PI*2);
    ctx.fill();

    ctx.restore();

}


// ==========================================
// DESENHO GERAL
// ==========================================

function draw() {

    drawBackground();

    drawFood();

    drawSnake();

}


// ==========================================
// INICIAR
// ==========================================

restartGame();

</script>

</body>
</html>
"""

components.html(
    html,
    height=790,
    scrolling=False
)

st.markdown("""
<div style="text-align:center;color:#72869f;font-size:12px;">
    SNAKE 3D • MOBILE EDITION • PYTHON + STREAMLIT + JAVASCRIPT
</div>
""", unsafe_allow_html=True)
"""

components.html(
    html,
    height=790,
    scrolling=False
)
