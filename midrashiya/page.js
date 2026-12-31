// Shows today's Hebrew date and the next Shabbat or holiday, by the clock in Israel.
(function () {
  var TZ = 'Asia/Jerusalem', now = new Date();
  function parts(d, o, cal) {
    o.timeZone = TZ;
    var r = {};
    new Intl.DateTimeFormat(cal || 'en-GB', o).formatToParts(d).forEach(function (p) { r[p.type] = p.value; });
    return r;
  }
  function letters(n) {
    var s = '', T = [[400, 'ת'], [300, 'ש'], [200, 'ר'], [100, 'ק'], [90, 'צ'], [80, 'פ'], [70, 'ע'], [60, 'ס'], [50, 'נ'], [40, 'מ'], [30, 'ל'], [20, 'כ'], [10, 'י'], [9, 'ט'], [8, 'ח'], [7, 'ז'], [6, 'ו'], [5, 'ה'], [4, 'ד'], [3, 'ג'], [2, 'ב'], [1, 'א']];
    n = n % 1000;
    T.forEach(function (t) {
      while (n >= t[0]) {
        if (n === 15) { s += 'טו'; n = 0; return; }
        if (n === 16) { s += 'טז'; n = 0; return; }
        s += t[1]; n -= t[0];
      }
    });
    return s.length > 1 ? s.slice(0, -1) + '״' + s.slice(-1) : s + '׳';
  }
  function dmy(iso) { var a = iso.split('-'); return +a[2] + '.' + +a[1] + '.' + a[0]; }

  var g = parts(now, { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' });
  var iso = g.year + '-' + g.month + '-' + g.day, clock = g.hour + ':' + g.minute;

  try {
    var h = parts(now, { day: 'numeric', month: 'long', year: 'numeric' }, 'he-u-ca-hebrew-nu-latn');
    var w = parts(now, { weekday: 'long' }, 'he').weekday;
    if (+h.day && +h.year) document.getElementById('today').textContent =
      w + ', ' + letters(+h.day) + ' ב' + h.month.replace(/^ב/, '') + ' ' + letters(+h.year) + ', ' + dmy(iso);
  } catch (e) { /* the page works without today's date */ }

  if (!document.getElementById('rows')) return; // the stories page has no times

  // Stay on this Shabbat until it ends, then move to the next one.
  var next = (window.SHABBAT || []).filter(function (s) { return s.x > iso || (s.x === iso && s.t[0][2] > clock); })[0];
  if (!next) { if (window.SHABBAT) document.querySelector('.board').hidden = true; return; }
  document.getElementById('sh').textContent = (next.n.indexOf('פרשת') === 0 ? 'שבת ' : '') + next.n;
  document.getElementById('shd').textContent = next.h + ', ' + dmy(next.d);
  document.getElementById('exh').textContent = new Date(next.x + 'T12:00Z').getUTCDay() === 6 ? 'צאת השבת' : 'צאת החג';
  var body = document.getElementById('rows');
  body.textContent = '';
  next.t.forEach(function (r) {
    var tr = document.createElement('tr');
    r.forEach(function (v, i) {
      var c = document.createElement(i ? 'td' : 'th');
      if (!i) c.scope = 'row';
      c.textContent = v; tr.appendChild(c);
    });
    body.appendChild(tr);
  });
})();
