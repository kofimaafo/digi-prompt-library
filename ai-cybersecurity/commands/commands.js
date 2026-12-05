/* Command shortcuts: copy the edited template from its box. */
(() => {
  'use strict';
  document.addEventListener('click', async e => {
    const b = e.target.closest('[data-copy-command]');
    if (!b) return;
    const text = b.closest('.cmd-card').querySelector('textarea').value;
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch {
      const area = document.createElement('textarea');
      area.value = text; area.style.position = 'fixed'; area.style.opacity = '0';
      document.body.append(area); area.select();
      try { ok = document.execCommand('copy'); } catch { ok = false; }
      area.remove();
    }
    const label = b.textContent;
    b.textContent = ok ? 'Copied' : 'Select and copy manually';
    b.dataset.ok = String(ok);
    setTimeout(() => { b.textContent = label; delete b.dataset.ok; }, 2200);
  });
})();
