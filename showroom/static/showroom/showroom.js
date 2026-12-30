/* Guna Cars — Interactive Showroom UX */

function formatINR(amount) {
  return '₹' + Math.round(amount).toLocaleString('en-IN');
}

function toggleMobileNav() {
  var nav = document.getElementById('mainNavLinks');
  if (nav) {
    nav.classList.toggle('open');
  }
}

function togglePassword(inputId) {
  var input = document.getElementById(inputId);
  if (!input) return;
  input.type = input.type === 'password' ? 'text' : 'password';
}

/* Color swatch selector on Car Detail */
function initSwatches() {
  var swatches = document.querySelectorAll('.swatch[data-color-name]');
  var label = document.getElementById('selectedColorName');
  var ring = document.getElementById('detailColorBadge');
  swatches.forEach(function (btn) {
    btn.addEventListener('click', function () {
      swatches.forEach(function (s) { s.classList.remove('active'); });
      btn.classList.add('active');
      if (label) label.textContent = btn.getAttribute('data-color-name');
      if (ring) ring.style.background = btn.getAttribute('data-color-hex');
    });
  });
}

/* Interactive Karnataka On-Road Price Estimator */
function initRtoCalculator() {
  var select = document.getElementById('rtoSelect');
  var wrapper = document.getElementById('onRoadCalc');
  if (!select || !wrapper) return;

  var exShowroom = Number(wrapper.getAttribute('data-ex-showroom') || 0);
  var isEv = wrapper.getAttribute('data-is-ev') === '1';

  var taxEl = document.getElementById('kaRoadTax');
  var insEl = document.getElementById('kaInsurance');
  var tcsEl = document.getElementById('kaTcs');
  var totalEl = document.getElementById('kaTotal');
  var noteEl = document.getElementById('kaTaxNote');

  function update() {
    var rto = select.value;
    var roadTax = 0;
    var note = '';

    if (isEv) {
      roadTax = exShowroom > 2500000 ? Math.round(exShowroom * 0.04) : 0;
      note = roadTax === 0
        ? 'Karnataka EV Policy 0% road tax exemption applied (' + rto + ')'
        : 'Karnataka EV slab (above ₹25L) estimate (' + rto + ')';
    } else {
      var rate = exShowroom < 1000000 ? 0.145 : (exShowroom < 2000000 ? 0.175 : 0.195);
      if (rto === 'KA-03') rate += 0.002;
      if (rto === 'KA-05') rate -= 0.001;
      roadTax = Math.round(exShowroom * rate);
      note = 'KA Life-Time Tax + Infra Cess estimate (' + rto + ')';
    }

    var insurance = Math.round(exShowroom * 0.036);
    var reg = 2850;
    var tcs = exShowroom > 1000000 ? Math.round(exShowroom * 0.01) : 0;
    var total = exShowroom + roadTax + insurance + reg + tcs;

    if (taxEl) taxEl.textContent = roadTax === 0 ? '₹0 (EV Exempt)' : formatINR(roadTax);
    if (insEl) insEl.textContent = formatINR(insurance);
    if (tcsEl) tcsEl.textContent = formatINR(tcs);
    if (totalEl) totalEl.textContent = formatINR(total);
    if (noteEl) noteEl.textContent = note;
  }

  select.addEventListener('change', update);
  update();
}

/* Interactive EMI Calculator */
function initEmiCalculator() {
  var box = document.getElementById('emiCalc');
  if (!box) return;
  var price = Number(box.getAttribute('data-onroad') || 0);
  var downSlider = document.getElementById('emiDown');
  var rateSlider = document.getElementById('emiRate');
  var tenureSlider = document.getElementById('emiTenure');

  var downVal = document.getElementById('emiDownVal');
  var rateVal = document.getElementById('emiRateVal');
  var tenureVal = document.getElementById('emiTenureVal');
  var monthlyEl = document.getElementById('emiMonthly');
  var loanEl = document.getElementById('emiLoanAmount');

  function recalc() {
    var downPct = Number(downSlider.value);
    var annualRate = Number(rateSlider.value);
    var months = Number(tenureSlider.value) * 12;
    var downAmt = Math.round(price * (downPct / 100));
    var principal = Math.max(0, price - downAmt);
    var r = annualRate / 12 / 100;
    var emi = r > 0
      ? (principal * r * Math.pow(1 + r, months)) / (Math.pow(1 + r, months) - 1)
      : principal / months;

    if (downVal) downVal.textContent = downPct + '% (' + formatINR(downAmt) + ')';
    if (rateVal) rateVal.textContent = annualRate.toFixed(1) + '% p.a.';
    if (tenureVal) tenureVal.textContent = tenureSlider.value + ' Years';
    if (monthlyEl) monthlyEl.textContent = formatINR(emi) + ' / mo';
    if (loanEl) loanEl.textContent = 'Loan: ' + formatINR(principal);
  }

  [downSlider, rateSlider, tenureSlider].forEach(function (el) {
    if (el) el.addEventListener('input', recalc);
  });
  recalc();
}

/* Form validation helpers for auth_project.guna forms */
function validateLoginForm() {
  var u = document.getElementById('login-username');
  var p = document.getElementById('login-password');
  if (!u || !p || u.value.trim() === '' || p.value === '') {
    alert('Please fill in both username and password.');
    return false;
  }
  return true;
}

function validateRegisterForm() {
  var p = document.getElementById('reg-password');
  var c = document.getElementById('reg-confirm');
  if (!p || !c) return true;
  if (p.value.length < 6) {
    alert('Password must be at least 6 characters long.');
    return false;
  }
  if (p.value !== c.value) {
    alert('Passwords do not match.');
    return false;
  }
  return true;
}

document.addEventListener('DOMContentLoaded', function () {
  initSwatches();
  initRtoCalculator();
  initEmiCalculator();
});
