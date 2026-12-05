/* Shared header behaviour: mobile menu, dropdown dismissal, sticky state. */
(function () {
  'use strict';
  document.documentElement.classList.add('nav-enhanced');
  function init() {
    var header = document.querySelector('.hv-header');
    if (!header) return;
    var headerIn = header.querySelector('.hv-header-in');
    var nav = header.querySelector('.hv-nav');
    var learningMenu = nav && nav.querySelector('.hv-dd-learn .hv-dd-panel');
    if (learningMenu && !learningMenu.querySelector('a[href="/vibe-coding/"]')) {
      var academy = document.createElement('a');
      academy.href = '/vibe-coding/';
      academy.textContent = 'Vibe Coding Academy';
      learningMenu.appendChild(academy);
    }
    if (nav && !nav.querySelector('a[href="/tasks/"]')) {
      var learnPanel = nav.querySelector('.hv-dd-learn .hv-dd-panel');
      if (learnPanel) {
        var taskLink = document.createElement('a');
        taskLink.href = '/tasks/';
        taskLink.textContent = 'Practical tasks';
        learnPanel.appendChild(taskLink);
        var roleplayLink = document.createElement('a');
        roleplayLink.href = '/roleplay/';
        roleplayLink.textContent = 'Role-play practice';
        learnPanel.appendChild(roleplayLink);
        var placementLink = document.createElement('a');
        placementLink.href = '/placement/';
        placementLink.textContent = 'AI skills test';
        learnPanel.appendChild(placementLink);
        var eventsLink = document.createElement('a');
        eventsLink.href = '/events/';
        eventsLink.textContent = 'Events';
        learnPanel.appendChild(eventsLink);
        var trainersLink = document.createElement('a');
        trainersLink.href = '/trainers/';
        trainersLink.textContent = 'Community Trainers';
        learnPanel.appendChild(trainersLink);
        var credentialsLink = document.createElement('a');
        credentialsLink.href = '/credentials/';
        credentialsLink.textContent = 'Practical credentials';
        learnPanel.appendChild(credentialsLink);
        var portfolioLink = document.createElement('a');
        portfolioLink.href = '/portfolio/';
        portfolioLink.textContent = 'Portfolio';
        learnPanel.appendChild(portfolioLink);
        var joinLink = document.createElement('a');
        joinLink.href = '/join/';
        joinLink.textContent = 'Join the community';
        learnPanel.appendChild(joinLink);
        var alt = document.querySelector('link[rel="alternate"][hreflang="fr"]');
        if (alt && alt.href) {
          var langLink = document.createElement('a');
          langLink.href = alt.href;
          langLink.hreflang = 'fr';
          langLink.textContent = 'Français';
          learnPanel.appendChild(langLink);
        }
      }
    }
    var dds = Array.prototype.slice.call(header.querySelectorAll('details.hv-dd'));
    var toggle = null;

    if (headerIn && nav) {
      toggle = headerIn.querySelector('.hv-menu-toggle');
      if (!toggle) {
        toggle = document.createElement('button');
        toggle.type = 'button';
        toggle.className = 'hv-menu-toggle';
        toggle.setAttribute('aria-controls', nav.id || 'site-nav');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', 'Open navigation menu');
        toggle.innerHTML = '<span class="hv-menu-icon" aria-hidden="true">☰</span><span class="hv-menu-text">Menu</span>';
        var authSlot = headerIn.querySelector('.auth-slot');
        if (authSlot) headerIn.insertBefore(toggle, authSlot.nextSibling);
        else headerIn.appendChild(toggle);
      }
    }
    function closeMenu(returnFocus) {
      header.classList.remove('menu-open');
      if (toggle) { toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', 'Open navigation menu'); toggle.querySelector('.hv-menu-icon').textContent = '☰'; }
      if (returnFocus && toggle) toggle.focus();
    }
    function openMenu() {
      header.classList.add('menu-open');
      if (toggle) { toggle.setAttribute('aria-expanded', 'true'); toggle.setAttribute('aria-label', 'Close navigation menu'); toggle.querySelector('.hv-menu-icon').textContent = '✕'; }
    }
    if (toggle && nav) toggle.addEventListener('click', function () {
      if (header.classList.contains('menu-open')) closeMenu(false); else openMenu();
    });
    if (nav) nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) closeMenu(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && header.classList.contains('menu-open')) closeMenu(true);
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 980) closeMenu(false); });

    function closeOnOutside(ev) {
      if (toggle && toggle.contains(ev.target)) return;
      dds.forEach(function (dd) {
        if (!dd.open || dd.contains(ev.target)) return;
        dd.open = false;
        var summary = dd.querySelector('summary');
        if (summary) summary.setAttribute('aria-expanded', 'false');
      });
    }
    document.addEventListener('click', closeOnOutside, true);
    document.addEventListener('keydown', function (ev) {
      dds.forEach(function (dd) {
        var summary = dd.querySelector('summary');
        if (ev.key === 'Escape' && dd.open) {
          dd.open = false;
          if (summary) { summary.setAttribute('aria-expanded', 'false'); summary.focus(); }
        }
        if ((ev.key === 'ArrowDown' || ev.key === 'Enter' || ev.key === ' ') && document.activeElement === summary) {
          if (ev.key === 'ArrowDown') { ev.preventDefault(); dd.open = true; }
        }
      });
    });
    dds.forEach(function (dd) {
      var summary = dd.querySelector('summary');
      if (!summary) return;
      summary.setAttribute('aria-expanded', dd.open ? 'true' : 'false');
      dd.addEventListener('toggle', function () { summary.setAttribute('aria-expanded', dd.open ? 'true' : 'false'); });
    });

    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () { header.classList.toggle('is-scrolled', window.scrollY > 8); ticking = false; });
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
