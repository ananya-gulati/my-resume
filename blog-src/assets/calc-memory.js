(function () {
  var presets = { // billions of parameters, layers, key/value heads, head size
    'llama-3.1-8b': [8.03, 32, 8, 128], 'llama-3.2-3b': [3.21, 28, 8, 128], 'llama-3.2-1b': [1.24, 16, 8, 64],
    'qwen2.5-14b': [14.8, 48, 8, 128], 'llama-3.1-70b': [70.6, 80, 8, 128]
  };
  var GB = Math.pow(2, 30), $ = function (id) { return document.getElementById(id); };
  var ids = ['m-params', 'm-layers', 'm-kv', 'm-head'];
  function estimate(b, layers, kv, head, bits, ctx) {
    var weights = b * 1e9 * bits / 8 / GB, cache = 2 * layers * kv * head * 2 * ctx / GB;
    return { weights: weights, cache: cache, total: weights + cache + 0.5 };
  }
  window.estimateMemory = estimate; window.memoryPresets = presets;
  function draw() {
    var v = ids.concat(['m-bits', 'm-ctx']).map(function (i) { return parseFloat($(i).value); });
    if (v.some(function (n) { return !(n > 0); })) { $('m-total').textContent = 'Fill in every box with a number above zero'; $('m-detail').textContent = ''; return; }
    var r = estimate.apply(null, v);
    $('m-total').textContent = 'About ' + r.total.toFixed(1) + ' GB';
    $('m-detail').textContent = r.weights.toFixed(1) + ' GB for weights, ' + r.cache.toFixed(1) + ' GB for context, 0.5 GB allowance for the runtime';
  }
  $('m-preset').addEventListener('change', function () {
    var p = presets[this.value];
    if (!p) document.querySelector('#memory-calc details').open = true;
    if (p) ids.forEach(function (id, i) { $(id).value = p[i]; });
    draw();
  });
  ids.forEach(function (id) { $(id).addEventListener('input', function () { $('m-preset').value = 'custom'; }); });
  $('memory-calc').addEventListener('input', draw);
  draw();
})();
