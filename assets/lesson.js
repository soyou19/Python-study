(function () {
  'use strict';

  function initLesson() {
    var lessonId = document.body.getAttribute('data-lesson-id') || 'lesson';
    var storageKey = 'dsh-teach-progress:' + lessonId;
    var memoryState = { solved: {}, answers: {} };
    var state = loadState();
    var exercises = Array.prototype.slice.call(document.querySelectorAll('[data-exercise]'));

    function loadState() {
      try {
        var raw = window.localStorage.getItem(storageKey);
        var parsed = raw ? JSON.parse(raw) : {};
        return { solved: parsed.solved || {}, answers: parsed.answers || {} };
      } catch (error) {
        return memoryState;
      }
    }

    function persistState() {
      memoryState = state;
      try { window.localStorage.setItem(storageKey, JSON.stringify(state)); } catch (error) { /* file:// or privacy mode */ }
    }

    function normalize(value) {
      return String(value == null ? '' : value)
        .replace(/[\uFF01-\uFF5E]/g, function (ch) { return String.fromCharCode(ch.charCodeAt(0) - 0xFEE0); })
        .replace(/\u3000/g, ' ')
        .replace(/[\u201c\u201d]/g, '"')
        .replace(/[\u2018\u2019]/g, "'")
        .trim()
        .replace(/\s+/g, ' ')
        .replace(/\s*([()+\-*/%<>=!:,\[\]\.])\s*/g, '$1');
    }

    function isSolved(ex) {
      return ex.classList.contains('is-solved');
    }

    function setStateLabel(ex) {
      var label = ex.querySelector('.exercise-state');
      if (label) { label.textContent = isSolved(ex) ? '已完成' : '待尝试'; }
    }

    function updateProgress() {
      var solved = exercises.filter(isSolved).length;
      var total = exercises.length;
      Array.prototype.forEach.call(document.querySelectorAll('[data-progress-count]'), function (node) { node.textContent = String(solved); });
      Array.prototype.forEach.call(document.querySelectorAll('[data-progress-total]'), function (node) { node.textContent = String(total); });
      Array.prototype.forEach.call(document.querySelectorAll('[data-progress-fill]'), function (node) { node.style.width = (total ? Math.round(solved * 100 / total) : 0) + '%'; });
      var hint = document.querySelector('[data-progress-hint]');
      if (hint) {
        hint.textContent = total > 0 && solved === total
          ? '全部答对。现在去运行程序；想分享结果或有疑问，随时找我。'
          : '点击选项或提交答案；答对就点亮。可以重试。';
      }
    }

    function markSolved(ex, feedback, message) {
      ex.classList.add('is-solved');
      ex.classList.remove('is-attempted-wrong');
      state.solved[ex.getAttribute('data-exercise')] = true;
      if (feedback && message) { feedback.textContent = message; }
      setStateLabel(ex);
      persistState();
      updateProgress();
      if (feedback && typeof feedback.focus === 'function') {
        feedback.setAttribute('tabindex', '-1');
        try { feedback.focus({ preventScroll: true }); } catch (error) { feedback.focus(); }
      }
    }

    function markWrong(ex, feedback, message) {
      ex.classList.add('is-attempted-wrong');
      if (feedback) { feedback.textContent = message || ex.getAttribute('data-hint') || '还不对，再想一步。'; }
    }

    function solveQuizFromState(quiz) {
      if (!state.solved[quiz.getAttribute('data-exercise')]) { return; }
      var correct = quiz.querySelector('.opt[data-correct="true"]');
      quiz.classList.add('is-solved');
      if (correct) { correct.classList.add('is-correct'); }
      Array.prototype.forEach.call(quiz.querySelectorAll('.opt'), function (option) { option.disabled = true; });
      var explanation = quiz.querySelector('.quiz-explanation');
      if (explanation) { explanation.hidden = false; }
      var feedback = quiz.querySelector('[data-quiz-feedback]');
      if (feedback) { feedback.textContent = quiz.getAttribute('data-success') || '正确。'; }
      setStateLabel(quiz);
    }

    function solveInputFromState(ex) {
      if (!state.solved[ex.getAttribute('data-exercise')]) { return; }
      var input = ex.querySelector('.answer-form input');
      var button = ex.querySelector('.answer-form button');
      var feedback = ex.querySelector('.answer-feedback');
      ex.classList.add('is-solved');
      if (input) { input.disabled = true; input.value = state.answers[ex.getAttribute('data-exercise')] || input.value; }
      if (button) { button.disabled = true; }
      if (feedback) { feedback.textContent = ex.getAttribute('data-success') || '正确。'; }
      setStateLabel(ex);
    }

    Array.prototype.forEach.call(document.querySelectorAll('.quiz'), function (quiz) {
      solveQuizFromState(quiz);
      var feedback = quiz.querySelector('[data-quiz-feedback]');
      Array.prototype.forEach.call(quiz.querySelectorAll('.opt'), function (option) {
        option.addEventListener('click', function () {
          if (quiz.classList.contains('is-solved') || option.disabled) { return; }
          if (option.getAttribute('data-correct') === 'true') {
            option.classList.add('is-correct');
            Array.prototype.forEach.call(quiz.querySelectorAll('.opt'), function (other) { other.disabled = true; });
            var explanation = quiz.querySelector('.quiz-explanation');
            if (explanation) { explanation.hidden = false; }
            markSolved(quiz, feedback, quiz.getAttribute('data-success') || '正确。');
          } else {
            option.classList.add('is-wrong');
            option.disabled = true;
            markWrong(quiz, feedback, quiz.getAttribute('data-hint'));
            var nextOption = quiz.querySelector('.opt:not([disabled])');
            if (nextOption) { nextOption.focus(); }
          }
        });
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll('.answer-check'), function (ex) {
      solveInputFromState(ex);
      var form = ex.querySelector('.answer-form');
      if (!form) { return; }
      var input = form.querySelector('input');
      var button = form.querySelector('button');
      var feedback = ex.querySelector('.answer-feedback');
      var accepted = (ex.getAttribute('data-answers') || '').split('||').map(normalize).filter(Boolean);
      form.addEventListener('submit', function (event) {
        event.preventDefault();
        if (ex.classList.contains('is-solved')) { return; }
        var raw = input.value;
        var answer = normalize(raw);
        if (!answer) {
          markWrong(ex, feedback, '先写一个答案，再检查。');
          input.focus();
          return;
        }
        if (accepted.indexOf(answer) !== -1) {
          input.disabled = true;
          if (button) { button.disabled = true; }
          state.answers[ex.getAttribute('data-exercise')] = raw.trim();
          markSolved(ex, feedback, ex.getAttribute('data-success') || '正确。');
        } else {
          markWrong(ex, feedback, ex.getAttribute('data-hint') || '还不对，再想一步。');
          input.select();
        }
      });
    });

    Array.prototype.forEach.call(exercises, setStateLabel);
    updateProgress();

    function showCopied(button) {
      if (!button.dataset.label) { button.dataset.label = button.textContent; }
      button.textContent = '已复制 ✓';
      button.classList.add('is-copied');
      window.setTimeout(function () {
        button.textContent = button.dataset.label;
        button.classList.remove('is-copied');
      }, 1600);
    }

    function fallbackCopy(text) {
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (error) { ok = false; }
      document.body.removeChild(area);
      return ok;
    }

    document.addEventListener('click', function (event) {
      var button = event.target.closest ? event.target.closest('[data-copy]') : null;
      if (!button) { return; }
      var selector = button.getAttribute('data-copy');
      var target = selector ? document.querySelector(selector) : null;
      if (!target) { return; }
      var text = (target.innerText || target.textContent || '').replace(/\u00a0/g, ' ').trim() + '\n';
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () { showCopied(button); }, function () { if (fallbackCopy(text)) { showCopied(button); } });
      } else if (fallbackCopy(text)) {
        showCopied(button);
      }
    });

    Array.prototype.forEach.call(document.querySelectorAll('[data-print]'), function (button) {
      button.addEventListener('click', function () { window.print(); });
    });

    Array.prototype.forEach.call(document.querySelectorAll('[data-reset-progress]'), function (button) {
      button.addEventListener('click', function () {
        if (window.confirm('重置本课的全部练习进度？')) {
          try { window.localStorage.removeItem(storageKey); } catch (error) { /* ignore */ }
          window.location.reload();
        }
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initLesson);
  } else {
    initLesson();
  }
})();
