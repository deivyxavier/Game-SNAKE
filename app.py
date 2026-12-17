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
