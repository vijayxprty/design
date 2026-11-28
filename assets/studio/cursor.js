(() => {
  const supportsPointer = matchMedia('(hover: hover) and (pointer: fine)');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const cursor = document.createElement('span');
  cursor.className = 'studio-cursor';
  cursor.setAttribute('aria-hidden', 'true');
  document.body.append(cursor);

  let frame = 0;
  let currentX, currentY, targetX, targetY;

  function render() {
    frame = 0;
    currentX += (targetX - currentX) * .35;
    currentY += (targetY - currentY) * .35;
    cursor.style.transform = `translate3d(${currentX.toFixed(1)}px, ${currentY.toFixed(1)}px, 0)`;

    if (Math.hypot(targetX - currentX, targetY - currentY) > .15) {
      frame = requestAnimationFrame(render);
    }
  }

  function hide() {
    cursor.classList.remove('is-visible', 'is-interactive');
    cancelAnimationFrame(frame);
    frame = 0;
  }

  document.addEventListener('pointermove', (event) => {
    if (!supportsPointer.matches || reducedMotion.matches || event.pointerType !== 'mouse') return;
    if (event.target.closest?.('.studio-hero')) {
      hide();
      return;
    }

    targetX = event.clientX;
    targetY = event.clientY;
    if (!cursor.classList.contains('is-visible')) {
      currentX = targetX;
      currentY = targetY;
      cursor.classList.add('is-visible');
    }
    cursor.classList.toggle('is-interactive', !!event.target.closest?.('a, button, summary, select'));
    if (!frame) frame = requestAnimationFrame(render);
  }, { passive: true });

  document.documentElement.addEventListener('pointerleave', hide);
  window.addEventListener('blur', hide);
  supportsPointer.addEventListener('change', hide);
  reducedMotion.addEventListener('change', hide);
})();
