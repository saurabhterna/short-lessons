'use strict';
const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const key = 'short-lessons.saved.v1';
const library = new Set(document.body.dataset.lessons.split(' '));
function loadSaved() {
  try {
    const ids = JSON.parse(localStorage.getItem(key) || '[]');
    return new Set(ids.filter(id => library.has(id)));
  } catch { return new Set(); }
}
let saved = loadSaved();
let toastTimer;
function toast(message) {
  $('#toast').textContent = message;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => $('#toast').textContent = '', 2200);
}
function refresh() {
  for (const button of $$('[data-save]')) {
    const active = saved.has(button.dataset.save);
    button.setAttribute('aria-pressed', active);
    button.title = active ? 'Remove from saved' : 'Save lesson';
    button.setAttribute('aria-label', button.title);
  }
  $('#count').textContent = saved.size;
  $('#count').hidden = !saved.size;
  if (!$('#q')) return;
  const bookmarks = location.hash === '#saved';
  $('#listTitle').textContent = bookmarks ? 'Saved lessons' : 'All lessons';
  $('.hero').hidden = bookmarks;
  for (const id of ['#all','#saved']) {
    const current = (id === '#saved') === bookmarks;
    $(id).classList.toggle('active',current);
    if (current) $(id).setAttribute('aria-current','page');
    else $(id).removeAttribute('aria-current');
  }
  const query = $('#q').value.trim().toLowerCase().split(/\s+/);
  const topic = $('#topic').value;
  let total = 0;
  for (const card of $$('.card')) {
    const text = [card.textContent, card.dataset.search, card.dataset.topic].join(' ').toLowerCase();
    card.hidden = (bookmarks && !saved.has(card.dataset.id)) ||
      (!!topic && topic !== card.dataset.topic) || !query.every(term => text.includes(term));
    if (!card.hidden) total++;
  }
  $('#total').textContent = total;
  $('#none').hidden = total !== 0;
  $('#none p').textContent = bookmarks && !saved.size ?
    'Use the bookmark on a lesson to save it on this device.' : 'No matching lessons. Try a different topic or search.';
}
for (const button of $$('[data-save]')) {
  button.addEventListener('click',() => {
    const id = button.dataset.save;
    if (saved.has(id)) saved.delete(id);
    else saved.add(id);
    try {
      localStorage.setItem(key, JSON.stringify([...saved]));
      toast(saved.has(id) ? 'Saved on this device' : 'Removed from saved');
    } catch { toast('Browser storage unavailable'); }
    refresh();
  });
}
window.addEventListener('pageshow', () => {
  saved = loadSaved();
  refresh();
});
if ($('#q')) {
  const reset = () => { $('#q').value = ''; $('#topic').value = ''; refresh(); };
  $('#q').addEventListener('input',refresh);
  $('#topic').addEventListener('change',refresh);
  $('#none button').onclick = () => { location.hash = ''; reset(); };
  window.addEventListener('hashchange',reset);
} else {
  const buttons = $$('[data-choice]');
  const quiz = $('.quiz');
  for (const button of buttons) {
    button.onclick = () => {
      const ok = button.dataset.choice === quiz.dataset.answer;
      for (const b of buttons) b.classList.remove('correct','wrong');
      button.classList.add(ok ? 'correct' : 'wrong');
      const [right, wrong] = {
        mr: ['बरोबर!', 'पुन्हा विचार करा.'],
        hi: ['सही!', 'फिर से सोचिए।']
      }[document.documentElement.lang] || ['Correct.', 'Try again.'];
      $('.quiz strong').textContent = ok ? right : wrong;
      $('.quiz p').hidden = false;
    };
  }
  $('#share').onclick = async () => {
    try { await navigator.clipboard.writeText(location.href); toast('Lesson link copied'); }
    catch { window.prompt('Copy this lesson link',location.href); }
  };
}
refresh();
