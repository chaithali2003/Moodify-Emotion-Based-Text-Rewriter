// Loader management: hide overlay after page load
window.addEventListener('load', () => {
  // keep loader visible for a short moment so animation is seen
  setTimeout(() => {
    const loader = document.getElementById('loader');
    if (loader) loader.classList.add('hidden');
    document.body.classList.add('loaded');
  }, 700);
});

const btn = document.getElementById('generate');
const input = document.getElementById('inputText');
const out = document.getElementById('outputText');
const select = document.getElementById('emotionSelect');
const emojiToggle = document.getElementById('emojiToggle');

btn.addEventListener('click', async () => {
  const text = input.value.trim();
  if (!text) { out.textContent = 'Please enter some text.'; return; }
  btn.disabled = true; btn.textContent = 'Rewriting...';
  try {
    const res = await fetch('/api/rewrite', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, emotion: select.value, emoji: emojiToggle.checked })
    });
    const j = await res.json();
    out.textContent = j.rewritten || '(no output)';
  } catch (e) {
    out.textContent = 'Error contacting the server.';
  } finally {
    btn.disabled = false; btn.textContent = 'Rewrite';
  }
});

// allow Enter (Ctrl+Enter) to submit from textarea
input.addEventListener('keydown', (e) => {
  if ((e.ctrlKey && e.key === 'Enter') || (e.key === 'Enter' && e.shiftKey === false && e.ctrlKey)) {
    e.preventDefault();
    btn.click();
  }
});

// small interactive logo hover (desktop)
const logo = document.querySelector('.logo');
if (logo) {
  logo.addEventListener('mouseenter', () => { logo.style.transform = 'scale(1.04) rotate(-2deg)'; });
  logo.addEventListener('mouseleave', () => { logo.style.transform = ''; });
}

// Dropdown animation: focus effect for select
const selectElem = document.getElementById('emotionSelect');
const selectWrapper = selectElem.closest('.select-wrapper');
selectElem.addEventListener('focus', () => {
  selectWrapper.style.animation = 'select-pulse .4s ease-out';
});
selectElem.addEventListener('change', () => {
  // Brief glow on change
  selectWrapper.style.opacity = '0.7';
  setTimeout(() => { selectWrapper.style.opacity = '1'; }, 150);
});
