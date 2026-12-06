/**
 * JP & Co. Technologies — website contact form handler (Google Apps Script)
 * Receives enquiries from jpandcotech.com/contact/ and emails them to info@jpandcotech.com.
 * Deploy: Deploy > New deployment > Web app > Execute as: Me > Who has access: Anyone.
 */
var TO = 'info@jpandcotech.com';
var MAX = { name: 120, email: 200, business: 160, projectType: 120, region: 80, timeline: 80, budget: 80, details: 5000 };

function doPost(e) {
  try {
    var data = {};
    if (e && e.postData && e.postData.contents) {
      try { data = JSON.parse(e.postData.contents); } catch (err) { data = e.parameter || {}; }
    } else if (e && e.parameter) {
      data = e.parameter;
    }

    // Spam trap: real visitors never fill this hidden field.
    if (data._gotcha || data.hpField) return json({ ok: true });

    var v = {};
    Object.keys(MAX).forEach(function (k) { v[k] = String(data[k] || '').trim().slice(0, MAX[k]); });

    if (!v.name || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email) || !v.projectType || v.details.length < 20) {
      return json({ ok: false, error: 'invalid' });
    }

    var rows = [
      ['Name', v.name], ['Email', v.email], ['Business', v.business], ['Project type', v.projectType],
      ['Based in', v.region], ['Start', v.timeline], ['Budget (USD)', v.budget]
    ].filter(function (r) { return r[1]; });

    var html = '<div style="font-family:Arial,sans-serif;font-size:14px;color:#0B1F3B">' +
      '<h2 style="font-size:18px;margin:0 0 12px">New enquiry from jpandcotech.com</h2>' +
      '<table cellpadding="6" style="border-collapse:collapse">' +
      rows.map(function (r) { return '<tr><td style="color:#5B6470;padding-right:16px">' + esc(r[0]) + '</td><td><strong>' + esc(r[1]) + '</strong></td></tr>'; }).join('') +
      '</table><h3 style="font-size:15px;margin:20px 0 8px">Project details</h3>' +
      '<p style="white-space:pre-wrap;line-height:1.5">' + esc(v.details) + '</p>' +
      '<p style="color:#5B6470;font-size:12px;margin-top:24px">Reply to this email to answer ' + esc(v.name) + ' directly.</p></div>';

    var text = rows.map(function (r) { return r[0] + ': ' + r[1]; }).join('\n') + '\n\nProject details:\n' + v.details;

    MailApp.sendEmail({
      to: TO,
      replyTo: v.email,
      name: 'JP & Co. website',
      subject: 'New enquiry: ' + v.projectType + ' — ' + v.name,
      body: text,
      htmlBody: html
    });
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: 'server' });
  }
}

function doGet() { return json({ ok: true, service: 'JP & Co. contact form' }); }

function json(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function esc(s) {
  return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
}

/** Run once from the editor to grant permission and send yourself a test email. */
function testSend() {
  doPost({ postData: { contents: JSON.stringify({ name: 'Test', email: TO, projectType: 'Test', details: 'This is a test enquiry from the Apps Script editor.' }) } });
}
