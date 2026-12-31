/* Kuendigung (/kuendigen) und Widerruf (/widerrufen), DE und EN. Bei Aenderungen ?v= in den vier Seiten hochzaehlen.
   Der Server speichert die Erklaerung und verschickt die Bestaetigung (src/declarations.js im Lizenzserver). */
(function () {
  'use strict';
  var WORKER = 'https://satk-license-worker.weathered-lake-eea9.workers.dev';
  var form = document.getElementById('declForm');
  var en = document.documentElement.lang === 'en', type = form.dataset.type;
  var L = en ? {
    sending: 'Sending …', name: 'Name', email: 'Email address', contract: 'Contract', reference: 'Order number or licence ID',
    kind: 'Type of cancellation', ordinary: 'ordinary cancellation', extraordinary: 'cancellation for cause', reason: 'Reason',
    end: 'End of contract', earliest: 'at the earliest possible date', received: 'Received on', via: 'Submitted with the button', number: 'Reference',
    statement: type === 'cancel' ? 'I cancel the contract named below.' : 'I withdraw from the contract named below.',
    button: type === 'cancel' ? '“Cancel now”' : '“Confirm withdrawal”',
    mailOk: 'We have sent a confirmation to {m}. If it does not arrive, please check your spam folder.',
    mailFail: 'Your declaration has been received, but the confirmation email could not be sent yet. We will try again within a day. Please save the confirmation here.',
    file: type === 'cancel' ? 'cancellation' : 'withdrawal',
    e_missing_fields: 'Please fill in the marked fields.', e_invalid_email: 'Please check the email address.', e_invalid_date: 'Please check the date.', e_too_long: 'The marked entry is too long.',
    e_too_many: 'Too many submissions in a short time. Nothing was sent.', e_other: 'That did not work, so your declaration has not been confirmed. Please try again.',
    byMail: 'You can also send it by email:', subject: type === 'cancel' ? 'Cancellation' : 'Withdrawal'
  } : {
    sending: 'Wird gesendet …', name: 'Name', email: 'E-Mail-Adresse', contract: 'Vertrag', reference: 'Bestellnummer oder Lizenz-ID',
    kind: 'Art der Kündigung', ordinary: 'ordentliche Kündigung', extraordinary: 'außerordentliche Kündigung', reason: 'Grund',
    end: 'Vertragsende', earliest: 'zum nächstmöglichen Zeitpunkt', received: 'Eingegangen am', via: 'Abgegeben über die Schaltfläche', number: 'Vorgang',
    statement: type === 'cancel' ? 'Ich kündige den unten genannten Vertrag.' : 'Ich widerrufe den unten genannten Vertrag.',
    button: type === 'cancel' ? '„jetzt kündigen“' : '„Widerruf bestätigen“',
    mailOk: 'Eine Bestätigung ist unterwegs an {m}. Kommt sie nicht an, sieh bitte im Spam-Ordner nach.',
    mailFail: 'Deine Erklärung ist eingegangen, die Bestätigung per E-Mail ging aber noch nicht hinaus. Wir versuchen es innerhalb eines Tages erneut. Speichere die Bestätigung bitte hier.',
    file: type === 'cancel' ? 'Kuendigung' : 'Widerruf',
    e_missing_fields: 'Bitte fülle die markierten Felder aus.', e_invalid_email: 'Bitte prüfe die E-Mail-Adresse.', e_invalid_date: 'Bitte prüfe das Datum.', e_too_long: 'Die markierte Angabe ist zu lang.',
    e_too_many: 'Zu viele Eingaben in kurzer Zeit. Es wurde nichts abgeschickt.', e_other: 'Das hat nicht geklappt, deine Erklärung ist nicht bestätigt. Bitte versuche es noch einmal.',
    byMail: 'Du kannst sie auch per E-Mail schicken:', subject: type === 'cancel' ? 'Kündigung' : 'Widerruf'
  };
  var $ = function (id) { return document.getElementById(id); };
  var err = $('declErr'), btn = $('declBtn'), label = btn.textContent, id = null, idFor = null, last = '';

  function uuid() {
    if (crypto.randomUUID) return crypto.randomUUID();
    var b = crypto.getRandomValues(new Uint8Array(16)), h = '';
    b.forEach(function (x) { h += ('0' + x.toString(16)).slice(-2); });
    return h.slice(0, 8) + '-' + h.slice(8, 12) + '-' + h.slice(12, 16) + '-' + h.slice(16, 20) + '-' + h.slice(20);
  }
  function radio(n) { var r = form.querySelector('input[name="' + n + '"]:checked'); return r ? r.value : ''; }
  function sync() {
    if (type !== 'cancel') return;
    $('reasonRow').hidden = radio('kind') !== 'extraordinary';
    $('dateRow').hidden = radio('end') !== 'date';
  }
  function collect() {
    var v = function (n) { return form.elements[n].value.trim(); };
    var d = { type: type, name: v('name'), email: v('email'), contract: v('contract'), reference: v('reference'), locale: en ? 'en' : 'de', website: v('website') };
    if (type === 'cancel') {
      d.kind = radio('kind');
      if (d.kind === 'extraordinary') d.reason = v('reason');
      if (radio('end') === 'date') d.end_date = v('end_date');
    }
    return d;
  }
  function fmt(date, opt) { return new Intl.DateTimeFormat(en ? 'en-GB' : 'de-DE', opt).format(date); }
  function lines(d, done) {
    var a = [[L.name, d.name], [L.email, d.email], [L.contract, d.contract]];
    if (d.reference) a.push([L.reference, d.reference]);
    if (type === 'cancel') {
      a.push([L.kind, L[d.kind]]);
      if (d.reason) a.push([L.reason, d.reason]);
      a.push([L.end, d.end_date ? fmt(new Date(d.end_date + 'T00:00:00Z'), { dateStyle: 'long', timeZone: 'UTC' }) : L.earliest]);
    }
    if (done) a.push([L.received, fmt(new Date(done.received_at * 1000), { dateStyle: 'long', timeStyle: 'long', timeZone: 'Europe/Berlin' })], [L.via, L.button], [L.number, done.id]);
    return a;
  }
  function asText(d, done) { return L.statement + '\n\n' + lines(d, done).map(function (x) { return x[0] + ': ' + x[1]; }).join('\n') + '\n'; }

  function mark(fields) {
    form.querySelectorAll('[aria-invalid]').forEach(function (e) { e.removeAttribute('aria-invalid'); });
    (fields || []).forEach(function (f, i) { var e = form.elements[f]; if (e && e.setAttribute) { e.setAttribute('aria-invalid', 'true'); if (!i) e.focus(); } });
  }
  function fail(code, fields, d) {
    var own = /^(missing_fields|invalid_email|invalid_date|too_long)$/.test(code);
    err.textContent = L['e_' + code] || L.e_other;
    if (!own) {
      var a = document.createElement('a');
      a.href = 'mailto:info@pegelwerk.com?subject=' + encodeURIComponent(L.subject) + '&body=' + encodeURIComponent(asText(d));
      a.textContent = 'info@pegelwerk.com';
      err.append(' ' + L.byMail + ' ', a);
    }
    err.hidden = false; mark(fields);
    if (!fields || !fields.length) err.scrollIntoView({ block: 'center' });
  }
  function success(d, r) {
    last = asText(d, r);
    var dl = $('doneList'); dl.textContent = '';
    lines(d, r).forEach(function (x) {
      var t = document.createElement('dt'), v = document.createElement('dd');
      t.textContent = x[0]; v.textContent = x[1]; dl.append(t, v);
    });
    $('doneMail').textContent = r.mail_sent ? L.mailOk.replace('{m}', function () { return d.email; }) : L.mailFail;
    $('declIntro').hidden = true; form.hidden = true; $('declDone').hidden = false;
    $('doneTitle').focus(); $('declDone').scrollIntoView({ block: 'center' });
  }

  form.addEventListener('change', sync); sync();
  form.addEventListener('submit', async function (ev) {
    ev.preventDefault();
    if (btn.disabled) return;
    var d = collect(), missing = ['contract', 'name', 'email'].filter(function (k) { return !d[k]; });
    if (d.kind === 'extraordinary' && !d.reason) missing.push('reason');
    if (type === 'cancel' && radio('end') === 'date' && !d.end_date) missing.push('end_date');
    err.hidden = true; mark();
    if (missing.length) return fail('missing_fields', missing, d);
    if (!form.elements.email.checkValidity()) return fail('invalid_email', ['email'], d);
    // Gleicher Inhalt behaelt seine Kennung: ein zweiter Versuch nach einem Abbruch legt nichts doppelt an.
    var key = JSON.stringify(d); if (key !== idFor) { id = uuid(); idFor = key; }
    btn.disabled = true; btn.textContent = L.sending;
    try {
      var resp = await fetch(WORKER + '/declaration', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(Object.assign({ id: id }, d)) });
      var r = await resp.json().catch(function () { return {}; });
      if (resp.ok && r.ok) success(d, r); else fail(r.error || 'other', r.fields, d);
    } catch (e) { fail('other', null, d); }
    btn.disabled = false; btn.textContent = label;
  });
  $('doneSave').addEventListener('click', function () {
    var a = document.createElement('a'), u = URL.createObjectURL(new Blob(['\ufeff' + last], { type: 'text/plain;charset=utf-8' }));
    a.href = u; a.download = L.file + '-pegelWERK.txt'; document.body.append(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(u); }, 10000);
  });
  $('donePrint').addEventListener('click', function () { window.print(); });
})();
