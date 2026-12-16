// Small browser-only tweaks added to pygbag's page at build time (build.sh).

// 1. Always fit the whole 470 x 640 game on screen, keeping its shape.
//    pygbag sizes the canvas for desktop, which overflows narrow phones.
//    Taps work anywhere in this game, so scaling doesn't affect controls.
const fit = document.createElement('style')
fit.textContent = `
  html, body { overflow: hidden; }
  #canvas {
    width: min(100vw, calc(100dvh * 470 / 640)) !important;
    height: auto !important;
    aspect-ratio: 470 / 640;
  }
`
document.head.append(fit)

// 2. Phone browsers need one tap before the game can start, and pygbag shows
//    a blank screen until then. On touch screens, show a hint until that tap.
if (window.matchMedia('(pointer: coarse)').matches) {
  const hint = document.createElement('div')
  hint.textContent = 'Tap anywhere to start Flappy Cosmo'
  Object.assign(hint.style, {
    position: 'fixed',
    inset: '0',
    zIndex: '1000',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    padding: '24px',
    textAlign: 'center',
    font: '600 22px system-ui, sans-serif',
    color: '#002e5d',
    pointerEvents: 'none',
  })
  document.body.append(hint)
  const hide = () => hint.remove()
  window.addEventListener('pointerdown', hide, { once: true, capture: true })
  window.addEventListener('touchstart', hide, { once: true, capture: true })
}
