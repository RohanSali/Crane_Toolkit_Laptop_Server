import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.161.0/build/three.module.js';
import { OrbitControls } from 'https://cdn.jsdelivr.net/npm/three@0.161.0/examples/jsm/controls/OrbitControls.js';

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x202020);

// Camera Setup
const camera = new THREE.PerspectiveCamera(
  75, 
  window.innerWidth / window.innerHeight,
  0.1,
  1000
);
camera.position.set(10, 10, 20);
camera.lookAt(0, 5, 0);  // Look at middle of crane height


// Renderer
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

// Orbit Controls
const controls = new OrbitControls(camera, renderer.domElement);
controls.update();

// Lights
const directionalLight = new THREE.DirectionalLight(0xffffff, 1);
directionalLight.position.set(10, 20, 10);
scene.add(directionalLight);

const ambientLight = new THREE.AmbientLight(0x404040); // Soft fill light
scene.add(ambientLight);

// Grid + Axes Helpers
scene.add(new THREE.GridHelper(50, 50));
scene.add(new THREE.AxesHelper(5));

// Load Scene Objects
fetch('sample_scene.json')
  .then(response => response.json())
  .then(data => {
    data.forEach(obj => {
      const { type, position, size, rotation = [0, 0, 0], color = [0.2, 0.8, 0.2, 1.0] } = obj;
      const [x, y, z] = position;
      const [sx, sy, sz] = size;

      const geometry = new THREE.BoxGeometry(sx, sy, sz);
      const material = new THREE.MeshPhongMaterial({
        color: new THREE.Color(color[0], color[1], color[2]),
        transparent: true,
        opacity: color[3]
      });

      const mesh = new THREE.Mesh(geometry, material);
      mesh.position.set(x, y + sy / 2, z);  // adjust to bottom-align
      mesh.rotation.set(rotation[0], rotation[1], rotation[2]);
      scene.add(mesh);
    });
  })
  .catch(error => {
    console.error("Error loading scene JSON:", error);
  });

// Render Loop
function animate() {
  requestAnimationFrame(animate);
  renderer.render(scene, camera);
}
animate();

// Handle resizing
window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});
