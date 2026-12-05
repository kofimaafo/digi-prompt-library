/* Lazy loader for the 2.17 MB prompt dataset. Only loaded when a prompt library section is opened. */
(function () {
  'use strict';
  var promise = null;
  var src = '/assets/js/data.js?v=20261124b';
  function load() {
    if (window.PROMPTS && window.PROMPTS.length) return Promise.resolve(window.PROMPTS);
    if (promise) return promise;
    promise = new Promise(function (resolve, reject) {
      var s = document.createElement('script');
      s.src = src;
      s.async = true;
      s.onload = function () { resolve(window.PROMPTS || []); };
      s.onerror = function () { promise = null; reject(new Error('Prompt data could not be loaded.')); };
      document.head.appendChild(s);
    });
    return promise;
  }
  window.PromptData = { load: load, loaded: function () { return !!(window.PROMPTS && window.PROMPTS.length); } };
})();
