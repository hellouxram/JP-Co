/* Workflow automation checklist: scores answers in the browser only. Nothing is sent or stored. */
(function () {
  'use strict';
  var form = document.querySelector('[data-checklist]');
  if (!form) return;
  var out = document.querySelector('[data-check-result]');
  var err = form.querySelector('[data-check-error]');
  var FIX = {
    1: 'It happens rarely. Automation pays back on tasks that repeat often.',
    2: 'The steps change each time. Agree one standard way of doing it first.',
    3: 'There is little copying between tools, so the gain may be small.',
    4: 'Much of the information is on paper. Move it into a digital form first.',
    5: 'The tools may not connect. We would check their integrations before promising anything.',
    6: 'Mistakes would not be caught. Add a person approving the result, at least at the start.',
    7: 'It takes under three hours a week. Check the time saved is worth the build.',
    8: 'Nobody owns the process. Name one owner before starting.',
    9: 'Delays cost little, so the business case rests on time saved alone.',
    10: 'The process is hard to explain. Map it on paper first; that is usually step one of the project.'
  };
  var esc = function (s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; };
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var score = 0, missing = 0, nos = [];
    for (var i = 1; i <= 10; i++) {
      var picked = form.querySelector('input[name="q' + i + '"]:checked');
      if (!picked) { missing++; continue; }
      if (picked.value === '1') score++; else nos.push(i);
    }
    if (missing) { err.hidden = false; err.focus && err.setAttribute('tabindex', '-1'); err.focus(); return; }
    err.hidden = true;
    var head, body, cta;
    if (score >= 8) {
      head = 'Strong candidate for automation';
      body = 'This task fits what automation does well. An AI Workflow Pilot would map it, build it on your accounts and keep a person approving the AI step.';
      cta = '<a class="btn btn-primary" href="/contact/?package=ai-workflow-pilot"><span>Ask about an AI Workflow Pilot</span></a>';
    } else if (score >= 5) {
      head = 'Worth a closer look';
      body = 'There is a real case here, but a few things need sorting first. Most of them come up in a scoping call anyway.';
      cta = '<a class="btn btn-primary" href="/contact/?package=ai-workflow-pilot"><span>Book a scoping call</span></a>';
    } else {
      head = 'Not ready yet';
      body = 'Automating this now would probably cost more than it saves. Fix the points below first, or pick a different task and try again.';
      cta = '<a class="btn btn-secondary" href="/guides/ai-automation-cost/"><span>Read the cost guide</span></a>';
    }
    var list = nos.length ? '<p class="list-title" style="margin-top:28px">What to look at</p><ul class="dash-list" role="list">' +
      nos.map(function (n) { return '<li>' + esc(FIX[n]) + '</li>'; }).join('') + '</ul>' : '';
    out.innerHTML = '<p class="eyebrow">Your result</p><p class="check-score"><strong>' + score + '</strong> / 10</p><h2>' + esc(head) + '</h2><p class="lead">' + esc(body) + '</p>' + list +
      '<div class="actions" style="margin-top:28px">' + cta + '<button type="button" class="btn btn-secondary" data-check-reset><span>Try another task</span></button></div>';
    out.hidden = false;
    out.focus();
    out.querySelector('[data-check-reset]').addEventListener('click', function () {
      form.reset(); out.hidden = true; out.innerHTML = ''; form.querySelector('input').focus();
    });
  });
})();
