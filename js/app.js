/* PCEP Practice Exams - app logic
   Hoodtronics LLC — Indianapolis, IN

   Plain JavaScript. No libraries, no network calls.
   All question text is inserted with textContent, never innerHTML. */
(function () {
  'use strict';

  const DATA = window.PCEP_DATA;
  const main = document.getElementById('main');
  if (!DATA) {
    main.textContent = 'The exam data failed to load. Check that js/exams-data.js sits next to this page.';
    return;
  }

  const LETTERS = 'ABCDE';
  const SESSION_KEY = 'pcep-practice-session-v1';
  const HISTORY_KEY = 'pcep-practice-history-v1';
  const PASS = DATA.meta.passPercent;
  const MINUTES = DATA.meta.minutes;

  const settings = { mode: 'exam', timed: true };
  let session = null;
  let timerId = null;
  let confirming = false;
  let reviewFilter = 'all';
  let focusAfter = null;
  let statusMessage = '';

  /* ------------------------------------------------------------ helpers */
  function append(el, child) {
    if (child === null || child === undefined || child === false) return;
    if (Array.isArray(child)) { child.forEach((c) => append(el, c)); return; }
    if (typeof child === 'string' || typeof child === 'number') {
      el.appendChild(document.createTextNode(String(child)));
    } else {
      el.appendChild(child);
    }
  }

  function h(tag, props, ...kids) {
    const el = document.createElement(tag);
    if (props) {
      Object.keys(props).forEach((k) => {
        const v = props[k];
        if (v === null || v === undefined || v === false) return;
        if (k === 'class') el.className = v;
        else if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), v);
        else el.setAttribute(k, v === true ? '' : v);
      });
    }
    kids.forEach((c) => append(el, c));
    return el;
  }

  /* Backticks in text become <code> elements. Everything else stays plain text. */
  function rich(text) {
    const frag = document.createDocumentFragment();
    String(text).split('`').forEach((part, i) => {
      frag.appendChild(i % 2 === 1 ? h('code', null, part) : document.createTextNode(part));
    });
    return frag;
  }

  function setMain(...nodes) {
    main.textContent = '';
    append(main, nodes);
  }

  function pad(n) { return n < 10 ? '0' + n : String(n); }
  function fmtClock(totalSeconds) {
    const s = Math.max(0, totalSeconds);
    return pad(Math.floor(s / 60)) + ':' + pad(s % 60);
  }
  function plural(n, word) { return n + ' ' + word + (n === 1 ? '' : 's'); }

  function getExam(id) {
    return DATA.exams.filter((e) => e.id === id)[0] || null;
  }

  function isCorrect(q, picked) {
    const a = q.answer.slice().sort();
    const p = (picked || []).slice().sort();
    return a.length === p.length && a.every((v, i) => v === p[i]);
  }

  function scoreExam(exam, answers) {
    const blocks = {};
    const wrong = [];
    const skipped = [];
    let correct = 0;
    exam.questions.forEach((q) => {
      const b = blocks[q.block] || (blocks[q.block] = { correct: 0, total: 0 });
      b.total += 1;
      const picked = answers[q.n] || [];
      if (!picked.length) skipped.push(q.n);
      if (isCorrect(q, picked)) { correct += 1; b.correct += 1; }
      else if (picked.length) wrong.push(q.n);
    });
    const total = exam.questions.length;
    return {
      correct, total, blocks, wrong, skipped,
      percent: Math.round((correct * 1000) / total) / 10
    };
  }

  /* ------------------------------------------------------------ storage */
  function saveSession() {
    try { localStorage.setItem(SESSION_KEY, JSON.stringify(session)); } catch (e) { /* storage may be blocked */ }
  }
  function loadSession() {
    try {
      const raw = localStorage.getItem(SESSION_KEY);
      if (!raw) return null;
      const s = JSON.parse(raw);
      const exam = s && getExam(s.examId);
      if (!exam || s.finished || typeof s.current !== 'number' || s.current < 0 || s.current >= exam.questions.length) return null;
      s.answers = s.answers || {};
      s.flags = s.flags || [];
      s.checked = s.checked || [];
      return s;
    } catch (e) { return null; }
  }
  function clearSession() {
    try { localStorage.removeItem(SESSION_KEY); } catch (e) { /* ignore */ }
  }
  function loadHistory() {
    try {
      const raw = localStorage.getItem(HISTORY_KEY);
      const list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list : [];
    } catch (e) { return []; }
  }
  function addHistory(entry) {
    try {
      const list = loadHistory();
      list.unshift(entry);
      localStorage.setItem(HISTORY_KEY, JSON.stringify(list.slice(0, 12)));
    } catch (e) { /* ignore */ }
  }
  function clearHistory() {
    try { localStorage.removeItem(HISTORY_KEY); } catch (e) { /* ignore */ }
  }

  /* -------------------------------------------------------------- timer */
  function stopTimer() {
    if (timerId) { clearInterval(timerId); timerId = null; }
  }
  function tick() {
    if (!session || session.finished || !session.endsAt) { stopTimer(); return; }
    const left = Math.max(0, Math.round((session.endsAt - Date.now()) / 1000));
    const el = document.getElementById('timer');
    if (el) {
      el.textContent = fmtClock(left);
      el.classList.toggle('low', left <= 300);
    }
    if (left <= 0) { finish(true); }
  }
  function startTimer() {
    stopTimer();
    if (!session || session.finished || !session.endsAt) return;
    tick();
    if (session && !session.finished) timerId = setInterval(tick, 1000);
  }

  /* ------------------------------------------------------------ routing */
  function render() {
    stopTimer();
    const m = /^#key-([a-z])$/i.exec(location.hash || '');
    const keyExam = m && getExam(m[1].toUpperCase());
    if (keyExam) {
      renderKey(keyExam);
    } else if (session && !session.finished) {
      renderQuestion();
      startTimer();
    } else if (session && session.finished) {
      renderResults();
    } else {
      renderHome();
    }
    afterRender();
  }

  function afterRender() {
    if (focusAfter === 'heading') {
      const t = document.getElementById('qtitle') || main.querySelector('h1, h2');
      window.scrollTo(0, 0);
      if (t) { t.setAttribute('tabindex', '-1'); t.focus({ preventScroll: true }); }
    } else if (focusAfter === 'feedback') {
      const f = document.getElementById('feedback');
      if (f) f.focus({ preventScroll: false });
    } else if (focusAfter === 'top') {
      window.scrollTo(0, 0);
      main.focus({ preventScroll: true });
    }
    focusAfter = null;
  }

  function goHome() {
    if (session && session.finished) session = null;
    if (location.hash) {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) { location.hash = ''; }
    }
    focusAfter = 'top';
    render();
  }

  /* --------------------------------------------------------------- home */
  const NUM_TEXT = ['No', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight'];

  function renderHome() {
    document.title = 'PCEP Practice Exams';
    const saved = loadSession();
    const past = loadHistory();
    setMain(
      h('h1', null, 'PCEP practice exams'),
      h('p', { class: 'lede' },
        NUM_TEXT[DATA.exams.length] + ' original practice exams for the Python Institute PCEP certification. ' +
        'Each has ' + DATA.exams[0].questions.length + ' questions, an answer key, and a full solution for every question.'),
      saved ? resumePanel(saved) : null,
      settingsPanel(),
      h('div', { class: 'exam-grid' }, DATA.exams.map(examCard)),
      past.length ? historyPanel(past) : null,
      aboutPanel()
    );
  }

  function resumePanel(saved) {
    const exam = getExam(saved.examId);
    const answered = Object.keys(saved.answers).filter((k) => saved.answers[k].length).length;
    return h('section', { class: 'panel', 'aria-labelledby': 'resume-h' },
      h('h2', { id: 'resume-h' }, 'Unfinished attempt'),
      h('p', null, exam.title + ', ' + (saved.mode === 'practice' ? 'practice mode' : 'exam mode') + '. ' +
        plural(answered, 'question') + ' answered. You were on question ' + (saved.current + 1) + '.'),
      h('div', { class: 'row' },
        h('button', { class: 'btn primary', type: 'button', onclick: () => {
          session = saved; confirming = false; focusAfter = 'heading'; render();
        } }, 'Resume ' + exam.title),
        h('button', { class: 'btn danger', type: 'button', onclick: () => { clearSession(); renderHome(); } }, 'Discard it')
      )
    );
  }

  function settingsPanel() {
    const modes = [
      ['exam', 'Exam mode', 'Answers and solutions appear after you finish. Best for a realistic test.'],
      ['practice', 'Practice mode', 'Check each answer as you go and read its solution right away.']
    ].map((m) => {
      const input = h('input', { type: 'radio', name: 'mode', value: m[0] });
      input.checked = settings.mode === m[0];
      input.addEventListener('change', () => { settings.mode = m[0]; });
      return h('label', { class: 'choice' }, input, h('span', null, h('strong', null, m[1]), m[2]));
    });
    const timed = h('input', { type: 'checkbox', id: 'timed' });
    timed.checked = settings.timed;
    timed.addEventListener('change', () => { settings.timed = timed.checked; });
    return h('section', { class: 'panel settings', 'aria-labelledby': 'set-h' },
      h('h2', { id: 'set-h' }, 'Choose how to take it'),
      h('fieldset', null, h('legend', null, 'Mode'), modes),
      h('label', { class: 'choice', for: 'timed' }, timed,
        h('span', null, h('strong', null, 'Use the ' + MINUTES + '-minute timer'),
          'The exam ends by itself when time runs out. Turn this off to take your time.'))
    );
  }

  function examCard(exam) {
    const blockItems = Object.keys(exam.blockCounts).map((b) =>
      h('li', null, h('span', null, 'Block ' + b + ': ' + DATA.meta.blocks[b]), h('span', null, String(exam.blockCounts[b]))));
    return h('article', { class: 'card exam-card', 'aria-labelledby': 'card-' + exam.id },
      h('h2', { id: 'card-' + exam.id }, exam.title),
      h('ul', { class: 'facts' },
        h('li', null, plural(exam.questions.length, 'question')),
        h('li', null, MINUTES + ' minutes'),
        h('li', null, 'Pass at ' + PASS + '%')),
      h('ul', { class: 'block-list', 'aria-label': 'Questions per block' }, blockItems),
      h('div', { class: 'row' },
        h('button', { class: 'btn primary', type: 'button', onclick: () => startExam(exam.id) }, 'Start ' + exam.title),
        h('a', { class: 'btn', href: '#key-' + exam.id }, 'Answer key'))
    );
  }

  function historyPanel(past) {
    const rows = past.map((e) => h('tr', null,
      h('td', null, new Date(e.date).toLocaleString()),
      h('td', null, 'Exam ' + e.examId),
      h('td', null, e.mode === 'practice' ? 'Practice' : 'Exam'),
      h('td', null, e.correct + ' / ' + e.total + ' (' + e.percent + '%)'),
      h('td', null, e.percent >= PASS ? 'Pass' : 'Not yet')));
    return h('section', { class: 'panel', 'aria-labelledby': 'hist-h' },
      h('h2', { id: 'hist-h' }, 'Your recent scores'),
      h('p', { class: 'muted small' }, 'Saved only in this browser on this device.'),
      h('div', { class: 'table-wrap' },
        h('table', null,
          h('thead', null, h('tr', null, h('th', null, 'Date'), h('th', null, 'Exam'), h('th', null, 'Mode'), h('th', null, 'Score'), h('th', null, 'Result'))),
          h('tbody', null, rows))),
      h('p', null, h('button', { class: 'btn small', type: 'button', onclick: () => { clearHistory(); renderHome(); } }, 'Clear saved scores'))
    );
  }

  function aboutPanel() {
    return h('section', { class: 'panel', 'aria-labelledby': 'about-h' },
      h('h2', { id: 'about-h' }, 'How it works'),
      h('ul', null,
        h('li', null, 'Questions follow the four PCEP exam blocks and use the same styles: output prediction, error types, and select-two items.'),
        h('li', null, 'Select-two questions are scored all or nothing. Single-answer questions score one point each.'),
        h('li', null, 'Every code answer in the key was checked by running the code in Python.'),
        h('li', null, 'Flag any question to revisit it. The question map shows answered and flagged questions.'),
        h('li', null, 'Your progress is saved in this browser, so you can close the page and resume later.'))
    );
  }

  /* -------------------------------------------------------- start / run */
  function startExam(id) {
    const now = Date.now();
    session = {
      examId: id, mode: settings.mode, timed: settings.timed,
      answers: {}, flags: [], checked: [], current: 0,
      startedAt: now, endsAt: settings.timed ? now + MINUTES * 60000 : null,
      finished: false
    };
    confirming = false;
    statusMessage = '';
    saveSession();
    focusAfter = 'heading';
    render();
  }

  function answeredCount(exam) {
    return exam.questions.filter((q) => (session.answers[q.n] || []).length).length;
  }

  function go(index) {
    const exam = getExam(session.examId);
    session.current = Math.min(Math.max(index, 0), exam.questions.length - 1);
    confirming = false;
    statusMessage = '';
    saveSession();
    focusAfter = 'heading';
    render();
  }

  function onPick(q, i, on) {
    const cur = (session.answers[q.n] || []).slice();
    let next;
    if (q.type === 'multi') {
      next = on ? cur.concat(i) : cur.filter((v) => v !== i);
      next.sort();
    } else {
      next = [i];
    }
    session.answers[q.n] = next;
    statusMessage = '';
    saveSession();
    refreshChrome();
  }

  function focusId(id) {
    const el = document.getElementById(id);
    if (el) el.focus();
  }

  function toggleFlag(q) {
    const at = session.flags.indexOf(q.n);
    if (at === -1) session.flags.push(q.n); else session.flags.splice(at, 1);
    saveSession();
    renderQuestion();
    startTimer();
    focusId('flag-btn');
  }

  function checkAnswer(q) {
    if (!(session.answers[q.n] || []).length) {
      statusMessage = 'Choose an answer first.';
      const s = document.getElementById('status');
      if (s) s.textContent = statusMessage;
      return;
    }
    if (session.checked.indexOf(q.n) === -1) session.checked.push(q.n);
    saveSession();
    focusAfter = 'feedback';
    render();
  }

  function leaveExam() {
    saveSession();
    stopTimer();
    session = null;
    focusAfter = 'top';
    render();
  }

  function finish(auto) {
    if (!session || session.finished) return;
    const exam = getExam(session.examId);
    const result = scoreExam(exam, session.answers);
    session.finished = true;
    session.finishedAt = auto && session.endsAt ? Math.min(Date.now(), session.endsAt) : Date.now();
    session.result = result;
    session.autoEnded = !!auto;
    stopTimer();
    clearSession();
    addHistory({
      examId: exam.id, mode: session.mode, correct: result.correct, total: result.total,
      percent: result.percent, date: new Date().toISOString()
    });
    confirming = false;
    reviewFilter = 'all';
    if (location.hash) {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) { /* ignore */ }
    }
    focusAfter = 'top';
    render();
  }

  /* ------------------------------------------------------ question view */
  function renderQuestion() {
    const exam = getExam(session.examId);
    const q = exam.questions[session.current];
    const total = exam.questions.length;
    const picked = session.answers[q.n] || [];
    const isChecked = session.checked.indexOf(q.n) !== -1;
    const practice = session.mode === 'practice';
    const locked = practice && isChecked;
    const flagged = session.flags.indexOf(q.n) !== -1;
    document.title = exam.title + ', question ' + q.n + ' of ' + total + ' | PCEP Practice Exams';

    const options = q.options.map((text, i) => {
      const input = h('input', {
        type: q.type === 'multi' ? 'checkbox' : 'radio',
        name: 'opt-' + q.n, value: String(i)
      });
      input.checked = picked.indexOf(i) !== -1;
      input.disabled = locked;
      input.addEventListener('change', () => onPick(q, i, input.checked));
      let cls = 'option';
      let badge = null;
      if (locked) {
        cls += ' locked';
        if (q.answer.indexOf(i) !== -1) { cls += ' correct'; badge = h('span', { class: 'badge good' }, 'Correct answer'); }
        else if (picked.indexOf(i) !== -1) { cls += ' wrong'; badge = h('span', { class: 'badge bad' }, 'Your answer'); }
      }
      const isCode = q.optionStyle === 'code';
      return h('label', { class: cls },
        input,
        h('span', { class: 'letter' }, LETTERS[i]),
        h('span', { class: 'otext' + (isCode ? ' is-code' : '') }, isCode ? text : rich(text), badge));
    });

    let feedback = null;
    if (locked) {
      const ok = isCorrect(q, picked);
      feedback = h('div', { class: 'feedback ' + (ok ? 'good' : 'bad'), id: 'feedback', tabindex: '-1', role: 'status' },
        h('strong', null, ok ? 'Correct' : 'Not quite. The right answer is ' + q.answer.map((a) => LETTERS[a]).join(' and ') + '.'),
        h('span', null, 'Solution: ', rich(q.why)));
    }

    const confirmPanel = confirming ? finishPanel(exam) : null;

    const timerEl = session.endsAt
      ? h('span', { class: 'timer', id: 'timer', role: 'timer', 'aria-label': 'Time left' }, fmtClock(Math.round((session.endsAt - Date.now()) / 1000)))
      : null;

    setMain(
      h('div', { class: 'exam-bar' },
        h('span', { class: 'title' }, exam.title + (practice ? ' · Practice mode' : ' · Exam mode')),
        h('span', { class: 'meta' },
          h('span', { id: 'counter' }, 'Question ' + q.n + ' of ' + total),
          h('span', { id: 'answered' }, answeredCount(exam) + ' answered'),
          timerEl,
          h('button', { class: 'btn small', type: 'button', onclick: leaveExam }, 'Save and exit'),
          h('button', { class: 'btn small primary', type: 'button', onclick: () => { confirming = true; renderQuestion(); startTimer(); focusId('fin-h'); } }, 'Finish'))),
      h('div', { class: 'progress', role: 'progressbar', 'aria-label': 'Questions answered', 'aria-valuemin': '0', 'aria-valuemax': String(total), 'aria-valuenow': String(answeredCount(exam)), id: 'prog' },
        h('div', { style: 'width:' + Math.round((answeredCount(exam) / total) * 100) + '%' })),
      h('div', { class: 'layout' },
        h('section', { class: 'card qcard', 'aria-labelledby': 'qtitle' },
          h('h2', { id: 'qtitle' }, 'Question ' + q.n),
          h('p', { class: 'qblock' }, 'Block ' + q.block + ': ' + DATA.meta.blocks[q.block]),
          h('p', { class: 'qtext' }, rich(q.text)),
          q.type === 'multi' ? h('p', { class: 'pick-note' }, 'Select two answers') : null,
          q.code ? h('pre', { class: 'code', tabindex: '0', 'aria-label': 'Code for question ' + q.n }, h('code', null, q.code)) : null,
          h('div', { class: 'options', role: 'group', 'aria-labelledby': 'qtitle' }, options),
          feedback,
          h('p', { class: 'status', id: 'status', role: 'status', 'aria-live': 'polite' }, statusMessage),
          h('div', { class: 'actions' },
            h('div', { class: 'group' },
              h('button', { class: 'btn', type: 'button', disabled: session.current === 0, onclick: () => go(session.current - 1) }, 'Previous'),
              h('button', { class: 'btn', type: 'button', id: 'flag-btn', 'aria-pressed': flagged ? 'true' : 'false', onclick: () => toggleFlag(q) }, flagged ? 'Flagged' : 'Flag for review')),
            h('div', { class: 'group' },
              practice && !isChecked ? h('button', { class: 'btn', type: 'button', onclick: () => checkAnswer(q) }, 'Check answer') : null,
              h('button', { class: 'btn primary', type: 'button', disabled: session.current === total - 1, onclick: () => go(session.current + 1) }, 'Next'))),
          confirmPanel),
        h('aside', { class: 'card palette', 'aria-label': 'Question map' },
          h('h3', null, 'Question map'),
          h('div', { class: 'pal-grid', id: 'pal-grid' }, paletteButtons(exam)),
          h('ul', { class: 'legend' },
            h('li', null, h('i', { class: 'l-ans' }), 'Answered'),
            h('li', null, h('i', { class: 'l-flag' }), '\u2691 Flagged'),
            h('li', null, h('i', { class: 'l-cur' }), 'Current')))
      )
    );
  }

  function finishPanel(exam) {
    const unanswered = exam.questions.length - answeredCount(exam);
    const flaggedCount = session.flags.length;
    return h('div', { class: 'finish-panel', role: 'alertdialog', 'aria-labelledby': 'fin-h' },
      h('h3', { id: 'fin-h', tabindex: '-1' }, 'Finish ' + exam.title + '?'),
      h('p', null,
        unanswered ? 'You have ' + plural(unanswered, 'unanswered question') + '. ' : 'You answered every question. ',
        flaggedCount ? plural(flaggedCount, 'question') + ' flagged for review. ' : '',
        'After you finish, you cannot change your answers.'),
      h('div', { class: 'row' },
        h('button', { class: 'btn primary', type: 'button', onclick: () => finish(false) }, 'Yes, finish and see my score'),
        h('button', { class: 'btn', type: 'button', onclick: () => { confirming = false; renderQuestion(); startTimer(); } }, 'Keep working')));
  }

  function paletteButtons(exam) {
    return exam.questions.map((pq, idx) => {
      const has = (session.answers[pq.n] || []).length > 0;
      const flagged = session.flags.indexOf(pq.n) !== -1;
      const checked = session.mode === 'practice' && session.checked.indexOf(pq.n) !== -1;
      let cls = 'pal-btn';
      if (has) cls += ' answered';
      if (flagged) cls += ' flagged';
      if (idx === session.current) cls += ' current';
      if (checked) cls += isCorrect(pq, session.answers[pq.n]) ? ' right' : ' miss';
      const parts = ['Question ' + pq.n, has ? 'answered' : 'not answered'];
      if (flagged) parts.push('flagged');
      if (checked) parts.push(isCorrect(pq, session.answers[pq.n]) ? 'correct' : 'incorrect');
      return h('button', {
        class: cls, type: 'button', 'aria-label': parts.join(', '),
        'aria-current': idx === session.current ? 'true' : null,
        onclick: () => go(idx)
      }, String(pq.n));
    });
  }

  /* Update the parts of the screen that change when an answer is picked,
     without rebuilding the whole page (so keyboard focus stays put). */
  function refreshChrome() {
    const exam = getExam(session.examId);
    const count = answeredCount(exam);
    const a = document.getElementById('answered');
    if (a) a.textContent = count + ' answered';
    const prog = document.getElementById('prog');
    if (prog) {
      prog.setAttribute('aria-valuenow', String(count));
      prog.firstChild.style.width = Math.round((count / exam.questions.length) * 100) + '%';
    }
    const grid = document.getElementById('pal-grid');
    if (grid) { grid.textContent = ''; append(grid, paletteButtons(exam)); }
    const s = document.getElementById('status');
    if (s) s.textContent = '';
  }

  /* ------------------------------------------------------------ results */
  function reviewBody(q, picked, showPicks) {
    const isCode = q.optionStyle === 'code';
    return h('div', { class: 'body' },
      h('p', { class: 'qblock' }, 'Block ' + q.block + ': ' + DATA.meta.blocks[q.block]),
      h('p', { class: 'qtext' }, rich(q.text)),
      q.type === 'multi' ? h('p', { class: 'pick-note' }, 'Select two answers') : null,
      q.code ? h('pre', { class: 'code', tabindex: '0', 'aria-label': 'Code for question ' + q.n }, h('code', null, q.code)) : null,
      h('ul', { class: 'ropts' }, q.options.map((text, i) => {
        const right = q.answer.indexOf(i) !== -1;
        const mine = showPicks && picked.indexOf(i) !== -1;
        let cls = '';
        if (right) cls = 'is-correct'; else if (mine) cls = 'is-picked-wrong';
        return h('li', { class: cls },
          h('span', { class: 'letter' }, LETTERS[i]),
          h('span', { class: 'otext' + (isCode ? ' is-code' : '') },
            isCode ? text : rich(text),
            right ? h('span', { class: 'badge good' }, 'Correct answer') : null,
            mine && !right ? h('span', { class: 'badge bad' }, 'Your answer') : null,
            mine && right ? h('span', { class: 'badge neutral' }, 'Your answer') : null));
      })),
      h('p', { class: 'solution' }, h('strong', null, 'Solution: '), rich(q.why)));
  }

  function renderResults() {
    const exam = getExam(session.examId);
    const r = session.result;
    const pass = r.percent >= PASS;
    const seconds = Math.round((session.finishedAt - session.startedAt) / 1000);
    document.title = exam.title + ' results | PCEP Practice Exams';

    const blockRows = Object.keys(r.blocks).map((b) => {
      const bl = r.blocks[b];
      const pct = Math.round((bl.correct / bl.total) * 100);
      return h('tr', null,
        h('td', null, 'Block ' + b + ': ' + DATA.meta.blocks[b]),
        h('td', null, bl.correct + ' / ' + bl.total + ' (' + pct + '%)'),
        h('td', null, h('div', { class: 'bar', role: 'img', 'aria-label': pct + ' percent' }, h('div', { style: 'width:' + pct + '%' }))));
    });

    const filters = [
      ['all', 'All', exam.questions.length],
      ['wrong', 'Incorrect', r.wrong.length],
      ['skipped', 'Unanswered', r.skipped.length],
      ['flagged', 'Flagged', session.flags.length]
    ];
    const list = h('div', { id: 'review-list' });
    const filterBar = h('div', { class: 'row', role: 'group', 'aria-label': 'Filter the review' });

    function drawReview() {
      filterBar.textContent = '';
      filters.forEach((f) => {
        filterBar.appendChild(h('button', {
          class: 'btn small', type: 'button', 'aria-pressed': reviewFilter === f[0] ? 'true' : 'false',
          onclick: () => { reviewFilter = f[0]; drawReview(); }
        }, f[1] + ' (' + f[2] + ')'));
      });
      list.textContent = '';
      const shown = exam.questions.filter((q) => {
        if (reviewFilter === 'wrong') return r.wrong.indexOf(q.n) !== -1;
        if (reviewFilter === 'skipped') return r.skipped.indexOf(q.n) !== -1;
        if (reviewFilter === 'flagged') return session.flags.indexOf(q.n) !== -1;
        return true;
      });
      if (!shown.length) list.appendChild(h('p', { class: 'muted' }, 'Nothing to show in this view.'));
      shown.forEach((q) => {
        const picked = session.answers[q.n] || [];
        const ok = isCorrect(q, picked);
        const tag = !picked.length
          ? h('span', { class: 'res-tag warn' }, 'Unanswered')
          : ok ? h('span', { class: 'res-tag good' }, 'Correct') : h('span', { class: 'res-tag bad' }, 'Incorrect');
        list.appendChild(h('details', { class: 'review-item' },
          h('summary', null, 'Question ' + q.n, tag,
            session.flags.indexOf(q.n) !== -1 ? h('span', { class: 'res-tag warn' }, '\u2691 Flagged') : null),
          reviewBody(q, picked, true)));
      });
    }
    drawReview();

    const other = DATA.exams.filter((e) => e.id !== exam.id)[0];

    setMain(
      h('h1', null, exam.title + ' results'),
      h('section', { class: 'panel', 'aria-labelledby': 'score-h' },
        h('h2', { id: 'score-h', class: 'muted small' }, session.autoEnded ? 'Time ran out' : 'Your score'),
        h('div', { class: 'score-hero' },
          h('div', { class: 'score-ring ' + (pass ? 'pass' : 'fail'), 'aria-hidden': 'true' },
            h('span', null, r.percent + '%', h('small', null, r.correct + ' of ' + r.total))),
          h('div', null,
            h('p', { class: 'verdict ' + (pass ? 'pass' : 'fail') }, pass ? 'Pass: ' + PASS + '% or higher' : 'Not yet: ' + PASS + '% is the pass mark'),
            h('p', null, 'You answered ' + r.correct + ' of ' + r.total + ' correctly in ' + fmtClock(seconds) + '. ' +
              (r.skipped.length ? plural(r.skipped.length, 'question') + ' left unanswered.' : 'No questions were left blank.')),
            h('div', { class: 'row' },
              h('button', { class: 'btn primary', type: 'button', onclick: () => { settings.mode = session.mode; settings.timed = session.timed; startExam(exam.id); } }, 'Retake ' + exam.title),
              other ? h('button', { class: 'btn', type: 'button', onclick: () => { settings.mode = session.mode; settings.timed = session.timed; startExam(other.id); } }, 'Try ' + other.title) : null,
              h('a', { class: 'btn', href: '#key-' + exam.id }, 'Full answer key'),
              h('button', { class: 'btn', type: 'button', onclick: goHome }, 'Home'))))),
      h('section', { class: 'panel', 'aria-labelledby': 'blk-h' },
        h('h2', { id: 'blk-h' }, 'Score by block'),
        h('div', { class: 'table-wrap' },
          h('table', { class: 'block-table' },
            h('thead', null, h('tr', null, h('th', null, 'Block'), h('th', null, 'Correct'), h('th', null, 'Progress'))),
            h('tbody', null, blockRows))),
        h('p', { class: 'muted small' }, 'Study the block with the lowest percentage first.')),
      h('section', { 'aria-labelledby': 'rev-h' },
        h('h2', { id: 'rev-h' }, 'Review every question'),
        filterBar, h('div', { style: 'height:12px' }), list)
    );
  }

  /* --------------------------------------------------------- answer key */
  function renderKey(exam) {
    document.title = exam.title + ' answer key | PCEP Practice Exams';
    const other = DATA.exams.filter((e) => e.id !== exam.id)[0];
    const inProgress = session && !session.finished;
    setMain(
      h('div', { class: 'row no-print' },
        h('a', { class: 'btn', href: '#', onclick: (e) => { e.preventDefault(); goHome(); } }, inProgress ? 'Back to your exam' : 'Home'),
        other ? h('a', { class: 'btn', href: '#key-' + other.id }, other.title + ' answer key') : null,
        h('button', { class: 'btn', type: 'button', onclick: () => window.print() }, 'Print this key'),
        !inProgress ? h('button', { class: 'btn primary', type: 'button', onclick: () => { goHome(); startExam(exam.id); } }, 'Take ' + exam.title) : null),
      h('h1', null, exam.title + ' answer key'),
      h('p', { class: 'lede' }, 'Correct answers and a short solution for each question. Take the exam first, then check your work here.'),
      h('section', { class: 'panel', 'aria-labelledby': 'quick-h' },
        h('h2', { id: 'quick-h' }, 'Quick key'),
        h('ul', { class: 'chips' }, exam.questions.map((q) =>
          h('li', null, h('strong', null, q.n + ' '), q.answer.map((a) => LETTERS[a]).join(', '))))),
      h('section', { 'aria-labelledby': 'sol-h' },
        h('h2', { id: 'sol-h' }, 'Solutions'),
        exam.questions.map((q) => h('div', { class: 'card key-q' },
          h('h3', null, 'Question ' + q.n),
          reviewBody(q, [], false))))
    );
    focusAfter = 'top';
  }

  /* --------------------------------------------------------------- init */
  document.getElementById('brand-link').addEventListener('click', (e) => {
    e.preventDefault();
    if (session && !session.finished) return;
    goHome();
  });
  window.addEventListener('hashchange', () => { focusAfter = 'top'; render(); });

  // A saved session is offered from the home screen, not opened automatically.
  render();
})();
