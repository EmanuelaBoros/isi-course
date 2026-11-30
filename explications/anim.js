/* Moteur minimal : l'étape visible pilote la scène.
   data-at="n"    -> classe "on" quand étape >= n
   data-only="a,b"-> classe "on" quand étape dans la liste
   data-hl="a,b"  -> classe "hl" quand étape dans la liste
   Événement "etape" (detail = numéro) pour les démos propres à chaque page. */
(function () {
  var etapes = Array.prototype.slice.call(document.querySelectorAll('.etape'));
  var scene = document.querySelector('.scene');
  var barre = document.querySelector('.progres i');
  var points = document.querySelector('.points');
  var cur = -1;
  var m = location.search.match(/etape=(\d+)/);
  var figé = !!m && window.scrollY === 0; // lien direct ?etape=N : on n'écoute le défilement qu'après le premier geste
  window.addEventListener('wheel', function () { figé = false; }, { once: true });
  window.addEventListener('touchstart', function () { figé = false; }, { once: true });
  window.addEventListener('keydown', function () { figé = false; }, { once: true });
  window.addEventListener('pointerdown', function () { figé = false; }, { once: true });
  var reduit = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function liste(v) { return String(v).split(',').map(Number); }

  function set(n) {
    if (n === cur) return;
    cur = n;
    scene.dataset.step = n;
    etapes.forEach(function (e, i) { e.classList.toggle('actif', i === n); });
    scene.querySelectorAll('[data-at]').forEach(function (e) { e.classList.toggle('on', n >= +e.dataset.at); });
    scene.querySelectorAll('[data-only]').forEach(function (e) { e.classList.toggle('on', liste(e.dataset.only).indexOf(n) >= 0); });
    scene.querySelectorAll('[data-hl]').forEach(function (e) { e.classList.toggle('hl', liste(e.dataset.hl).indexOf(n) >= 0); });
    if (barre) barre.style.width = ((n + 1) / etapes.length * 100) + '%';
    if (points) Array.prototype.forEach.call(points.children, function (b, i) { b.setAttribute('aria-current', i === n ? 'true' : 'false'); });
    document.dispatchEvent(new CustomEvent('etape', { detail: n }));
  }

  function aller(i) {
    i = Math.max(0, Math.min(etapes.length - 1, i));
    etapes[i].scrollIntoView({ behavior: reduit ? 'auto' : 'smooth', block: 'center' });
    set(i);
  }

  if (points) {
    etapes.forEach(function (e, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Étape ' + (i + 1));
      b.addEventListener('click', function () { aller(i); });
      points.appendChild(b);
    });
  }
  var prec = document.getElementById('prec'), suiv = document.getElementById('suiv');
  if (prec) prec.addEventListener('click', function () { aller(cur - 1); });
  if (suiv) suiv.addEventListener('click', function () { aller(cur + 1); });

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting && !figé) set(etapes.indexOf(en.target)); });
  }, { rootMargin: '-45% 0px -45% 0px', threshold: 0 });
  etapes.forEach(function (e) { io.observe(e); });

  window.addEventListener('keydown', function (ev) {
    if (/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) return;
    if (ev.key === 'ArrowRight' || ev.key === 'ArrowDown' && ev.altKey) aller(cur + 1);
    if (ev.key === 'ArrowLeft' || ev.key === 'ArrowUp' && ev.altKey) aller(cur - 1);
  });

  set(0);
  if (m) { var k = Math.min(+m[1], etapes.length - 1); set(k); etapes[k].scrollIntoView({ block: 'center' }); }
})();
