import * as THREE from './three/three.module.js';
import { OrbitControls } from './three/controls/OrbitControls.js';

async function loadScene() {
  const response = await fetch('./sample_scene.json');
  return await response.json();
}

function createObject(objData) {
  const { type, position, size, color } = objData;
  let geometry, material;

  if (type === 'crane' || type === 'bounding_box') {
    geometry = new THREE.BoxGeometry(...size);
    material = new THREE.MeshStandardMaterial({
      color: new THREE.Color(...(color || [0.5, 0.5, 0.5])),
      transparent: !!color,
      opacity: color ? color[3] || 1.0 : 1.0
    });
  }

  const mesh = new THREE.Mesh(geometry, material);
  mesh.position.set(position[0], position[1] + size[1] / 2, position[2]); // raise to sit on ground
  return mesh;
}

(async function init() {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0xeeeeee);

  const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
  camera.position.set(10, 10, 20);
  camera.lookAt(0, 5, 0);

  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setSize(window.innerWidth, window.innerHeight);
  document.body.appendChild(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);

  const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
  scene.add(ambientLight);
  const dirLight = new THREE.DirectionalLight(0xffffff, 1);
  dirLight.position.set(5, 10, 7.5);
  scene.add(dirLight);

  const sceneData = await loadScene();
  sceneData.forEach(obj => scene.add(createObject(obj)));

  function animate() {
    requestAnimationFrame(animate);
    controls.update();
    renderer.render(scene, camera);
  }
  animate();
})();
