/* In-page YouTube player for AI Foundations video tutorials. */
(function () {
  'use strict';
  var dialog;
  var frame;
  var titleEl;
  var authorEl;
  var lastFocus;

  function makeDialog() {
    dialog = document.createElement('dialog');
    dialog.className = 'af-video-dialog';
    dialog.id = 'af-video-dialog';
    dialog.setAttribute('aria-labelledby', 'af-video-title');
    dialog.innerHTML =
      '<div class="af-video-dialog-head">' +
        '<div><p class="af-video-kicker">Video tutorial</p><h2 id="af-video-title">Video</h2></div>' +
        '<button type="button" class="a11y-btn" id="af-video-close">Close</button>' +
      '</div>' +
      '<div class="af-video-frame-wrap"><iframe id="af-video-frame" title="Video tutorial" src="about:blank" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>' +
      '<p class="af-video-note" id="af-video-author"></p>' +
      '<p class="af-video-note">The video is supplied by YouTube and loads only after you press play. It is an optional external resource; the lesson works without it.</p>';
    document.body.appendChild(dialog);
    titleEl = dialog.querySelector('#af-video-title');
    authorEl = dialog.querySelector('#af-video-author');
    frame = dialog.querySelector('#af-video-frame');
    dialog.querySelector('#af-video-close').addEventListener('click', close);
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog) close();
    });
    dialog.addEventListener('close', function () {
      frame.src = 'about:blank';
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    });
  }

  function open(button) {
    if (!dialog) makeDialog();
    lastFocus = button;
    titleEl.textContent = button.getAttribute('data-video-title') || 'Video tutorial';
    authorEl.textContent = 'Source: ' + (button.getAttribute('data-video-author') || 'YouTube') + ' · YouTube';
    frame.title = 'Video: ' + titleEl.textContent;
    frame.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(button.getAttribute('data-video-id')) + '?autoplay=1&rel=0&modestbranding=1';
    dialog.showModal();
    var closeBtn = dialog.querySelector('#af-video-close');
    if (closeBtn) closeBtn.focus();
  }

  function close() {
    if (dialog) dialog.close();
  }

  document.addEventListener('click', function (event) {
    var button = event.target.closest('[data-video-id]');
    if (!button) return;
    event.preventDefault();
    open(button);
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && dialog && dialog.open) {
      event.preventDefault();
      close();
    }
  });
})();
