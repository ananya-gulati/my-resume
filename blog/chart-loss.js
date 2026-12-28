// Draws the loss curve from the table beneath it, so the numbers live in one place.
(function () {
  var fig = document.getElementById('loss-chart'), plot = fig.querySelector('.chart-plot'), NS = 'http://www.w3.org/2000/svg';
  var data = [].map.call(fig.querySelectorAll('tbody tr'), function (r) {
    return [parseInt(r.cells[0].textContent.replace(/,/g, ''), 10), parseFloat(r.cells[1].textContent)];
  });
  var best = data.reduce(function (a, b) { return b[1] < a[1] ? b : a; }), cur = -1;
  function el(parent, name, attrs, text) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    parent.appendChild(e); return e;
  }
  function draw() {
    var W = plot.clientWidth, small = W < 480, H = small ? 240 : 300, L = 34, R = 14, T = 14, B = 42;
    plot.textContent = '';
    var svg = el(plot, 'svg', { viewBox: '0 0 ' + W + ' ' + H, role: 'img', tabindex: 0, 'aria-label': 'Line chart. Validation loss falls from 2.12 at step 2,000 to a low of 1.22 at step 58,000. Use the arrow keys to read each point.' });
    var x = function (s) { return L + (W - L - R) * s / 60000; }, y = function (v) { return T + (H - T - B) * (2.2 - v) / 1.2; };
    [1.0, 1.4, 1.8, 2.2].forEach(function (v) {
      el(svg, 'line', { x1: L, x2: W - R, y1: y(v), y2: y(v), 'class': 'grid' });
      el(svg, 'text', { x: L - 8, y: y(v) + 4, 'text-anchor': 'end' }, v.toFixed(1));
    });
    (small ? [0, 30000, 60000] : [0, 10000, 20000, 30000, 40000, 50000, 60000]).forEach(function (s) {
      el(svg, 'text', { x: x(s), y: H - B + 18, 'text-anchor': s === 60000 ? 'end' : s ? 'middle' : 'start' }, s.toLocaleString('en-US'));
    });
    el(svg, 'text', { x: (L + W - R) / 2, y: H - 4, 'text-anchor': 'middle' }, 'Training steps');
    var cross = el(svg, 'line', { y1: T, y2: H - B, 'class': 'cross', visibility: 'hidden' });
    el(svg, 'path', { d: data.map(function (d, i) { return (i ? 'L' : 'M') + x(d[0]).toFixed(1) + ' ' + y(d[1]).toFixed(1); }).join(''), 'class': 'line' });
    el(svg, 'circle', { cx: x(best[0]), cy: y(best[1]), r: 5, 'class': 'dot' });
    el(svg, 'text', { x: x(best[0]) + 6, y: y(best[1]) + 22, 'text-anchor': 'end', 'class': 'end' }, 'Best: ' + best[1].toFixed(2) + ' at step ' + best[0].toLocaleString('en-US'));
    var dot = el(svg, 'circle', { r: 5, 'class': 'dot', visibility: 'hidden' });
    var tip = document.createElement('div'), val = document.createElement('strong'), lab = document.createElement('span');
    tip.className = 'chart-tip'; tip.hidden = true; tip.append(val, lab); plot.appendChild(tip);
    function show(i) {
      cur = Math.max(0, Math.min(data.length - 1, i));
      var d = data[cur], px = x(d[0]);
      val.textContent = d[1].toFixed(3); lab.textContent = 'Step ' + d[0].toLocaleString('en-US'); tip.hidden = false;
      tip.style.left = (px > W / 2 ? px - tip.offsetWidth - 12 : px + 12) + 'px';
      cross.setAttribute('x1', px); cross.setAttribute('x2', px); dot.setAttribute('cx', px); dot.setAttribute('cy', y(d[1]));
      cross.setAttribute('visibility', 'visible'); dot.setAttribute('visibility', 'visible');
    }
    function hide() { tip.hidden = true; cross.setAttribute('visibility', 'hidden'); dot.setAttribute('visibility', 'hidden'); }
    svg.addEventListener('pointermove', function (e) {
      var r = svg.getBoundingClientRect();
      show(Math.round((e.clientX - r.left - L) / (W - L - R) * 30) - 1);
    });
    svg.addEventListener('pointerleave', hide); svg.addEventListener('blur', hide);
    svg.addEventListener('focus', function () { if (svg.matches(':focus-visible')) show(cur < 0 ? data.length - 1 : cur); });
    svg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); show(cur + (e.key === 'ArrowLeft' ? -1 : 1)); }
    });
  }
  var w = 0;
  new ResizeObserver(function () { if (plot.clientWidth !== w) { w = plot.clientWidth; draw(); } }).observe(plot);
})();
