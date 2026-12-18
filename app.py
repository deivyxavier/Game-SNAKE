manicraft/
 ├── index.html
 ├── script.js
 └── three.min.js
<!DOCTYPE html>
<html>
<head>
    <title>Manicraft Prototype</title>
    <style>
        body { margin: 0; overflow: hidden; }
        canvas { display: block; }
    </style>
</head>
<body>
    <script src="three.min.js"></script>
    <script src="script.js"></script>
</body>
</html>// Cena, câmera e renderizador
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x87CEEB);

const camera = new THREE.PerspectiveCamera(75, window.innerWidth/window.innerHeight, 0.1, 1000);
camera.position.set(5, 5, 5);

const renderer = new THREE.WebGLRenderer();
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

// Luz
const light = new THREE.DirectionalLight(0xffffff, 1);
light.position.set(10, 20, 10);
scene.add(light);

// Função para criar blocos
function createBlock(x, y, z) {
    const geometry = new THREE.BoxGeometry(1, 1, 1);
    const material = new THREE.MeshLambertMaterial({ color: 0x8B4513 });
    const block = new THREE.Mesh(geometry, material);
    block.position.set(x, y, z);
    scene.add(block);
}

// Gera um chão de blocos
for (let x = -10; x < 10; x++) {
    for (let z = -10; z < 10; z++) {
        createBlock(x, 0, z);
    }
}

// Controle básico da câmera
document.addEventListener("keydown", (e) => {
    const speed = 0.3;
    if (e.key === "w") camera.position.z -= speed;
    if (e.key === "s") camera.position.z += speed;
    if (e.key === "a") camera.position.x -= speed;
    if (e.key === "d") camera.position.x += speed;
    if (e.key === " ") camera.position.y += speed;
});

// Loop de animação
function animate() {
    requestAnimationFrame(animate);
    renderer.render(scene, camera);
}
animate();
