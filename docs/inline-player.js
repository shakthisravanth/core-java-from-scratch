(function () {
  var data = window.COURSE_ANIMATIONS;
  if (!data) return;

  var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var compact = window.matchMedia('(max-width: 660px)');

  function runJavaOnline(sourceCode) {
    // Strip leading `public` on top-level class so single-file runners (e.g. prog.java) compile any class name.
    var normalized = sourceCode.replace(/\bpublic\s+(class|interface|enum|record)\b/g, '$1');
    return fetch('https://wandbox.org/api/compile.json', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ compiler: 'openjdk-head', code: normalized })
    })
      .then(function (res) {
        if (!res.ok) throw new Error('Runner HTTP ' + res.status);
        return res.json();
      })
      .then(function (json) {
        var out = (json.program_output || '') + (json.program_error || '');
        var cmp = (json.compiler_output || '') + (json.compiler_error || '');
        var exitOk = json.status === '0' && !json.program_error;
        if (!exitOk) {
          return { ok: false, text: (cmp || out || 'Compilation or runtime failed').trim() };
        }
        return { ok: true, text: (out || cmp || '(Program finished with no output)').trim() };
      })
      .catch(function () {
        return fetch('https://emkc.org/api/v2/piston/execute', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            language: 'java',
            version: '*',
            files: [{ name: 'Main.java', content: normalized }]
          })
        })
          .then(function (res) {
            if (!res.ok) throw new Error('Runner HTTP ' + res.status);
            return res.json();
          })
          .then(function (json) {
            var run = json.run || {};
            var cmp = json.compile || {};
            if (cmp.code && cmp.code !== 0) {
              return { ok: false, text: (cmp.stderr || cmp.stdout || 'Compilation failed').trim() };
            }
            if (run.code && run.code !== 0) {
              return { ok: false, text: (run.stderr || run.stdout || ('Runtime error (exit code ' + run.code + ')')).trim() };
            }
            if (run.stderr && !run.stdout) {
              return { ok: false, text: run.stderr.trim() };
            }
            return { ok: true, text: ((run.stdout || '') + (run.stderr || '') || '(Program finished with no output)').trim() };
          });
      });
  }

  document.querySelectorAll('.inline-lab[data-example]').forEach(function (root) {
    var key = root.getAttribute('data-example');
    var entry = data[key];
    if (!entry) return;

    var svgMarkup = entry[1];
    var points = entry[2];
    var steps = entry[3];
    var sourceText = entry[7] || '';
    var meta = entry[8] || { runOnline: true, reason: '', localCmd: 'javac -d out examples/' + key + '.java\njava -cp out ' + key };

    // Hide duplicate static Java code block right above this studio when JS enhances it.
    var prevEl = root.previousElementSibling;
    for (var scan = 0; scan < 3 && prevEl; scan++) {
      if (prevEl.classList && prevEl.classList.contains('code-wrap') && prevEl.querySelector('code.language-java')) {
        prevEl.style.display = 'none';
        break;
      }
      if (prevEl.tagName === 'PRE' && prevEl.querySelector('code.language-java')) {
        prevEl.style.display = 'none';
        break;
      }
      prevEl = prevEl.previousElementSibling;
    }

    var view = root.querySelector('.lab-view');
    var zoom = root.querySelector('.lab-zoom-input');
    var prev = root.querySelector('.lab-prev');
    var play = root.querySelector('.lab-play');
    var next = root.querySelector('.lab-next');
    var replay = root.querySelector('.lab-replay');
    var reset = root.querySelector('.lab-reset');
    var speed = root.querySelector('.lab-speed');
    var seek = root.querySelector('.lab-seek');
    var codeEl = root.querySelector('.lab-code');
    var explainEl = root.querySelector('.lab-explain');
    var changesEl = root.querySelector('.lab-changes');
    var stateEl = root.querySelector('.lab-state');
    var outputEl = root.querySelector('.lab-output');

    // Build Scrimba-style split-pane workspace (Code Editor on Left | Visual Stage on Right).
    var split = document.createElement('div');
    split.className = 'lab-split';

    var editorPane = document.createElement('div');
    editorPane.className = 'lab-editor-pane';

    var editorBar = document.createElement('div');
    editorBar.className = 'lab-editor-bar';
    editorBar.innerHTML =
      '<span class="lab-file-tab">' + key + '.java</span>' +
      '<div class="lab-editor-actions">' +
      '<button type="button" class="lab-edit-btn">Edit Code</button>' +
      (meta.runOnline
        ? '<button type="button" class="lab-run-btn" title="Sends code to external sandbox (Wandbox, fallback Piston)">▶ Run Online</button>'
        : '<button type="button" class="lab-run-btn lab-local-btn" title="' + meta.reason + '">Run Locally</button>') +
      '<button type="button" class="lab-restore-btn" hidden>Reset</button>' +
      '</div>';

    var codeViewer = document.createElement('div');
    codeViewer.className = 'lab-code-viewer';
    var sourceLines = sourceText.split('\n');
    var lineEls = sourceLines.map(function (ln, idx) {
      var row = document.createElement('div');
      row.className = 'lab-line';
      var num = document.createElement('span');
      num.className = 'lab-ln';
      num.textContent = String(idx + 1);
      var txt = document.createElement('span');
      txt.className = 'lab-lt';
      txt.textContent = ln || ' ';
      row.appendChild(num);
      row.appendChild(txt);
      codeViewer.appendChild(row);
      return row;
    });

    var textarea = document.createElement('textarea');
    textarea.className = 'lab-textarea';
    textarea.spellcheck = false;
    textarea.value = sourceText;
    textarea.hidden = true;
    textarea.setAttribute('aria-label', key + '.java editor');

    textarea.addEventListener('keydown', function (e) {
      if (e.key === 'Tab') {
        e.preventDefault();
        var s = textarea.selectionStart;
        var end = textarea.selectionEnd;
        textarea.value = textarea.value.slice(0, s) + '    ' + textarea.value.slice(end);
        textarea.selectionStart = textarea.selectionEnd = s + 4;
      }
    });

    editorPane.appendChild(editorBar);
    editorPane.appendChild(codeViewer);
    editorPane.appendChild(textarea);

    var stagePane = document.createElement('div');
    stagePane.className = 'lab-stage-pane';
    stagePane.appendChild(view);

    split.appendChild(editorPane);
    split.appendChild(stagePane);

    var head = root.querySelector('.lab-head');
    head.insertAdjacentElement('afterend', split);

    var editBtn = editorBar.querySelector('.lab-edit-btn');
    var runBtn = editorBar.querySelector('.lab-run-btn');
    var restoreBtn = editorBar.querySelector('.lab-restore-btn');
    var editing = false;

    function setEditMode(on) {
      editing = on;
      codeViewer.hidden = on;
      textarea.hidden = !on;
      editBtn.textContent = on ? 'Watch Mode' : 'Edit Code';
      restoreBtn.hidden = !on && textarea.value === sourceText;
      if (on) {
        stop();
        textarea.focus();
      }
    }

    editBtn.addEventListener('click', function () {
      setEditMode(!editing);
    });

    codeViewer.addEventListener('click', function () {
      setEditMode(true);
    });

    restoreBtn.addEventListener('click', function () {
      textarea.value = sourceText;
      setEditMode(false);
      go(index >= 0 ? index : 0);
    });

    runBtn.addEventListener('click', function () {
      stop();
      if (!meta.runOnline) {
        codeEl.textContent = 'Local Run · ' + key + '.java';
        explainEl.textContent = meta.reason + ' — run it in your terminal instead:';
        changesEl.textContent = '';
        stateEl.replaceChildren();
        outputEl.textContent = meta.localCmd;
        return;
      }
      var codeToRun = editing ? textarea.value : sourceText;
      runBtn.disabled = true;
      runBtn.textContent = 'Running…';
      codeEl.textContent = 'External Sandbox · ' + key + '.java';
      explainEl.textContent = 'Sending code to external sandbox (Wandbox, fallback Piston)…';
      changesEl.textContent = '';
      stateEl.replaceChildren();
      outputEl.textContent = 'Compiling…';

      runJavaOnline(codeToRun)
        .then(function (result) {
          explainEl.textContent = result.ok
            ? 'External sandbox run finished. Edit the code on the left to experiment!'
            : 'Compiler or runtime reported an error — fix the code and click ▶ Run Online again.';
          outputEl.textContent = result.text;
        })
        .catch(function () {
          explainEl.textContent = 'Could not reach external sandbox (offline or rate-limited).';
          outputEl.textContent = meta.localCmd;
        })
        .finally(function () {
          runBtn.disabled = false;
          runBtn.textContent = '▶ Run Online';
        });
    });

    // Isolate SVG <style> keyframes and #arrow IDs per example via Shadow DOM.
    var shadow = view.attachShadow({ mode: 'open' });
    shadow.innerHTML =
      '<style>:host{display:block}svg{width:100%;height:auto;display:block;max-height:50vh}:host(.enlarged) svg{max-height:none;min-width:860px}</style>' +
      svgMarkup;

    var svg = shadow.querySelector('svg');
    if (!svg) return;
    svg.setAttribute('aria-hidden', 'true');

    var animations = svg.getAnimations({ subtree: true });
    animations.forEach(function (a) { a.pause(); });
    var frame0 = animations.find(function (a) { return a.animationName === 'frame0'; });
    var duration = frame0 ? frame0.effect.getTiming().duration : 10000;
    var ends = points.map(function (p) { return duration * p / 100; });

    seek.max = ends.length - 1;

    var index = -1;
    var landedState = null;
    var time = 0;
    var job = 0;
    var last = 0;
    var stepped = true;
    var singleStep = false;

    function fitDiagram() {
      var enlarged = zoom.checked;
      root.classList.toggle('lab-enlarged', enlarged);
      view.classList.toggle('enlarged', enlarged);
      var focus = compact.matches && !enlarged;
      var height = svg.getAttribute('height');
      svg.style.aspectRatio = focus ? '920 / 272' : '960 / ' + height;
      svg.setAttribute('viewBox', focus ? '20 182 920 272' : '0 0 960 ' + height);
    }

    compact.addEventListener('change', fitDiagram);
    zoom.addEventListener('change', fitDiagram);
    fitDiagram();

    function highlightLine(lineNo) {
      for (var n = 0; n < lineEls.length; n++) {
        var active = lineNo && n + 1 === lineNo;
        lineEls[n].classList.toggle('active', Boolean(active));
      }
      if (lineNo && lineEls[lineNo - 1]) {
        var el = lineEls[lineNo - 1];
        var top = el.offsetTop;
        var bottom = top + el.offsetHeight;
        if (top < codeViewer.scrollTop) {
          codeViewer.scrollTop = Math.max(0, top - 24);
        } else if (bottom > codeViewer.scrollTop + codeViewer.clientHeight) {
          codeViewer.scrollTop = bottom - codeViewer.clientHeight + 24;
        }
      }
    }

    function draw(t) {
      time = t;
      var i = ends.findIndex(function (end) { return t < end; });
      if (i < 0) i = ends.length - 1;
      var position = reducedMotion.matches ? ends[i] - 1 : t;
      for (var k = 0; k < animations.length; k++) {
        animations[k].currentTime = position;
      }
      var landed = position >= (ends[i - 1] || 0) + steps[i][4];
      if (index === i && landedState === landed) return;
      landedState = landed;
      index = i;
      seek.value = i;
      prev.disabled = i === 0;
      next.disabled = i === ends.length - 1;

      var step = steps[i];
      codeEl.textContent = (i + 1) + '/' + ends.length + '  ' + step[0];
      explainEl.textContent = step[1];
      changesEl.textContent = landed ? step[2] : '';
      highlightLine(step[6]);

      var values = landed ? step[5] : (steps[i - 1] ? steps[i - 1][5] : []);
      stateEl.replaceChildren.apply(stateEl, values.map(function (val) {
        var item = document.createElement('span');
        item.textContent = val;
        if (landed && step[2].indexOf(val.split(' · ')[0] + ' →') !== -1) {
          item.className = 'changed';
        }
        return item;
      }));
      outputEl.textContent = landed ? step[3] : (steps[i - 1] ? steps[i - 1][3] : '');
    }

    function stop() {
      singleStep = false;
      cancelAnimationFrame(job);
      job = 0;
      play.textContent = 'Play';
    }

    function go(i) {
      if (editing) setEditMode(false);
      stepped = true;
      stop();
      draw(ends[i] - 50);
    }

    function tick(now) {
      var rate = Number(speed.value) || 1;
      if (singleStep && time + (now - last) * rate >= ends[index] - 1) {
        go(index);
        return;
      }
      draw(Math.min(duration - 1, time + Math.max(0, now - last) * rate));
      last = now;
      if (time >= duration - 1) stop();
      else job = requestAnimationFrame(tick);
    }

    play.addEventListener('click', function () {
      if (editing) setEditMode(false);
      if (job) return stop();
      if (time >= duration - 1 || (stepped && (index === 0 || index === ends.length - 1))) {
        draw(0);
      } else if (stepped) {
        draw(ends[index] + 1);
      }
      stepped = false;
      last = performance.now();
      play.textContent = 'Pause';
      job = requestAnimationFrame(tick);
    });

    replay.addEventListener('click', function () {
      if (editing) setEditMode(false);
      stop();
      singleStep = true;
      stepped = false;
      draw((ends[index - 1] || 0) + 1);
      last = performance.now();
      play.textContent = 'Pause';
      job = requestAnimationFrame(tick);
    });

    prev.addEventListener('click', function () { go(Math.max(0, index - 1)); });
    next.addEventListener('click', function () { go(Math.min(ends.length - 1, index + 1)); });
    reset.addEventListener('click', function () { go(0); });
    seek.addEventListener('input', function () { go(Number(seek.value)); });

    go(0);
  });
})();
