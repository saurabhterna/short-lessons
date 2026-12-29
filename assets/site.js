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
const say = {
  mr: {right:'बरोबर!', wrong:'पुन्हा विचार करा.', save:'धडा सेव्ह करा', unsave:'सेव्हमधून काढा', saved:'या फोनवर सेव्ह झालं', removed:'सेव्हमधून काढलं', copied:'लिंक कॉपी झाली', copy:'ही लिंक कॉपी करा'},
  hi: {right:'सही!', wrong:'फिर से सोचिए।', save:'पाठ सेव करें', unsave:'सेव से हटाएँ', saved:'इस फ़ोन पर सेव हो गया', removed:'सेव से हटा दिया', copied:'लिंक कॉपी हो गई', copy:'यह लिंक कॉपी करें'}
}[document.documentElement.lang] || {right:'Correct.', wrong:'Try again.', save:'Save lesson', unsave:'Remove from saved', saved:'Saved on this device', removed:'Removed from saved', copied:'Lesson link copied', copy:'Copy this lesson link'};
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
    button.title = active ? say.unsave : say.save;
    button.setAttribute('aria-label', button.title);
  }
  $('#count').textContent = saved.size;
  $('#count').hidden = !saved.size;
  if (!$('#q')) return;
  // Home page: shelves of four per group. Searching or opening Saved lists every match in one grid.
  const shelves = $('.shelves');
  const bookmarks = !!shelves && location.hash === '#saved';
  const query = $('#q').value.trim().toLowerCase();
  const topic = $('#topic') ? $('#topic').value : '';
  const everything = !bookmarks && !query && !topic;
  if (shelves) {
    $('.hero').hidden = bookmarks;
    shelves.classList.toggle('flat', !everything);
    $('#listTitle').textContent = bookmarks ? 'Saved lessons' : query ? 'Search results' : 'All lessons';
    $('.groups a').toggleAttribute('aria-current', !bookmarks);
    if (!bookmarks) $('.groups a').setAttribute('aria-current', 'page');
  }
  for (const id of ['#all','#saved']) {
    const current = (id === '#saved') === bookmarks;
    $(id).classList.toggle('active',current);
    if (current && shelves) $(id).setAttribute('aria-current','page');
    else $(id).removeAttribute('aria-current');
  }
  let total = 0;
  for (const card of $$('.card')) {
    const text = [card.textContent, card.dataset.search, card.dataset.topic].join(' ').toLowerCase();
    const match = (!bookmarks || saved.has(card.dataset.id)) &&
      (!topic || topic === card.dataset.topic) && query.split(/\s+/).every(term => text.includes(term));
    card.hidden = everything ? 'more' in card.dataset : !match;
    if (match) total++;
  }
  $('#total').textContent = total;
  $('#none').hidden = total !== 0;
  $('#none p').textContent = bookmarks && !saved.size ?
    'Use the bookmark on a lesson to save it on this device.' : $('#none p').dataset.text;
}
for (const button of $$('[data-save]')) {
  button.addEventListener('click',() => {
    const id = button.dataset.save;
    if (saved.has(id)) saved.delete(id);
    else saved.add(id);
    try {
      localStorage.setItem(key, JSON.stringify([...saved]));
      toast(saved.has(id) ? say.saved : say.removed);
    } catch { toast('Browser storage unavailable'); }
    refresh();
  });
}
window.addEventListener('pageshow', () => {
  saved = loadSaved();
  refresh();
});
if ($('#q')) {
  const reset = () => { $('#q').value = ''; if ($('#topic')) $('#topic').value = ''; refresh(); };
  $('#q').addEventListener('input',refresh);
  if ($('#topic')) $('#topic').addEventListener('change',refresh);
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
      $('.quiz strong').textContent = ok ? say.right : say.wrong;
      $('.quiz p').hidden = false;
    };
  }
  $('#share').onclick = async () => {
    try { await navigator.clipboard.writeText(location.href); toast(say.copied); }
    catch { window.prompt(say.copy,location.href); }
  };
}
refresh();
