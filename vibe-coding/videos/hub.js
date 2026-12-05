(() => {
  'use strict';
  const cards = [...document.querySelectorAll('[data-film]')];
  const form = document.querySelector('[data-video-filters]');
  if (form) {
    form.hidden = false;
    const apply = () => {
      const fields = new FormData(form);
      const q = String(fields.get('q') || '').trim().toLocaleLowerCase();
      let shown = 0;
      for (const card of cards) {
        card.hidden = !(card.textContent.toLocaleLowerCase().includes(q) && (!fields.get('level') || card.dataset.level === fields.get('level')) && (!fields.get('group') || card.dataset.group === fields.get('group')) && (!fields.get('platform') || card.dataset.platform === fields.get('platform')));
        if (!card.hidden) shown++;
        else card.querySelector('[data-close-player]')?.click();
      }
      document.querySelector('[data-total]').textContent = `${shown} of ${cards.length} videos shown.`;
    };
    form.addEventListener('input', apply);
    form.addEventListener('reset', () => setTimeout(apply, 0));
    apply();
  }
  document.querySelectorAll('[data-embed]').forEach(button => {
    const id = button.dataset.embed;
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
    button.hidden = false;
    button.addEventListener('click', () => {
      const region = button.parentElement.querySelector('[data-player]');
      if (region.firstChild) return;
      const frame = document.createElement('iframe');
      frame.title = button.dataset.title;
      frame.src = `https://www.youtube-nocookie.com/embed/${id}?cc_load_policy=1`;
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      frame.allow = 'encrypted-media; picture-in-picture; fullscreen';
      frame.allowFullscreen = true;
      frame.width = '640'; frame.height = '360';
      const close = document.createElement('button'); close.type = 'button'; close.dataset.closePlayer = ''; close.textContent = 'Close player';
      close.addEventListener('click', () => { region.replaceChildren(); button.hidden = false; button.focus(); });
      region.append(close, frame); button.hidden = true; close.focus();
    });
  });
})();
