(function () {
  var $ = function (id) { return document.getElementById(id); };
  function cost(tokens, epochs, tps, setup, rate) {
    var train = tokens * epochs / tps / 3600;
    return { train: train, hours: train + setup, cost: (train + setup) * rate };
  }
  window.gpuCost = cost;
  function draw() {
    var v = ['g-tokens', 'g-epochs', 'g-tps', 'g-setup', 'g-rate'].map(function (i) { return parseFloat($(i).value); });
    if (v.some(function (n, i) { return !(i === 3 ? n >= 0 : n > 0); })) { $('g-total').textContent = 'Fill in every box with a number'; $('g-detail').textContent = ''; return; }
    var r = cost.apply(null, v);
    $('g-total').textContent = 'About $' + r.cost.toFixed(2);
    $('g-detail').textContent = r.train.toFixed(1) + ' hours of training plus ' + v[3] + ' hours of setup, billed at $' + v[4].toFixed(2) + ' an hour';
  }
  $('gpu-calc').addEventListener('input', draw);
  draw();
})();
