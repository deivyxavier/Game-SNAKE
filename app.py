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
