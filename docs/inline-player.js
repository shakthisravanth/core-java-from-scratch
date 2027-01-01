(function () {
  var data = window.COURSE_ANIMATIONS;
  if (!data) return;

  var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var compact = window.matchMedia('(max-width: 660px)');

  document.querySelectorAll('.inline-lab[data-example]').forEach(function (root) {
    var key = root.getAttribute('data-example');
    var entry = data[key];
    if (!entry) return;

    var svgMarkup = entry[1];
    var points = entry[2];
    var steps = entry[3];
    var primaryFile = key + '.java';
    var meta = entry[8];
    var sources = meta.sources || { [primaryFile]: entry[7] };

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

    var inputEl = root.querySelector('.lab-input');
    var split = document.createElement('div');
    split.className = 'lab-split';
    var editorPane = document.createElement('details');
    editorPane.className = 'lab-editor-pane';
    var narrow = window.matchMedia('(max-width: 900px)');
    editorPane.open = !narrow.matches;
    narrow.addEventListener('change', function () { editorPane.open = !narrow.matches; });

    var editorSummary = document.createElement('summary');
    editorSummary.textContent = 'Source code';
    var editorBar = document.createElement('div');
    editorBar.className = 'lab-editor-bar';
    var filePicker = document.createElement('select');
    filePicker.setAttribute('aria-label', 'Source file');
    for (var file of Object.keys(sources)) filePicker.add(new Option(file, file));
    var fileLabel = document.createElement('span');
    fileLabel.className = 'lab-file-tab';
    fileLabel.textContent = primaryFile;
    editorBar.append(Object.keys(sources).length > 1 ? filePicker : fileLabel);
    var editorActions = document.createElement('div');
    editorActions.className = 'lab-editor-actions';
    editorActions.innerHTML = '<button type="button" class="lab-edit-btn">Edit code</button>' +
      '<button type="button" class="lab-copy-edit" hidden>Copy edited code</button>' +
      '<button type="button" class="lab-restore-btn" hidden>Reset edits</button>';
    editorBar.append(editorActions);

    var codeViewer = document.createElement('div');
    codeViewer.className = 'lab-code-viewer';
    codeViewer.tabIndex = 0;
    codeViewer.setAttribute('aria-label', 'Java source');
    var textarea = document.createElement('textarea');
    textarea.className = 'lab-textarea';
    textarea.spellcheck = false;
    textarea.hidden = true;
    var editHelp = document.createElement('p');
    editHelp.className = 'lab-edit-help';
    editHelp.textContent = 'Copy edits into your local Java file before running. Playback follows the original example.';
    editHelp.hidden = true;
    editorPane.append(editorSummary, editorBar, codeViewer, textarea, editHelp);

    var stagePane = document.createElement('div');
    stagePane.className = 'lab-stage-pane';
    stagePane.append(view, root.querySelector('.lab-controls'), seek, root.querySelector('.lab-status'));
    split.append(stagePane, editorPane);
    root.querySelector('.lab-head').insertAdjacentElement('afterend', split);

    var commandPanel = document.createElement('details');
    commandPanel.className = 'lab-commands';
    commandPanel.innerHTML = '<summary class="lab-run-btn">Run Locally</summary>' +
      '<p>Paste these commands in a terminal at the repository root.</p>' +
      '<pre class="lab-command-text"></pre><button type="button">Copy commands</button>';
    var commandText = commandPanel.querySelector('pre');
    commandText.textContent = meta.localCmd;
    root.append(commandPanel);

    function copyText(button, value) {
      var label = button.textContent;
      if (!navigator.clipboard) {
        button.textContent = 'Select and copy manually';
        return;
      }
      navigator.clipboard.writeText(value).then(function () {
        button.textContent = 'Copied';
      }, function () {
        button.textContent = 'Select and copy manually';
      }).finally(function () {
        setTimeout(function () { button.textContent = label; }, 1600);
      });
    }
    var copyCommands = commandPanel.querySelector('button');
    copyCommands.addEventListener('click', function () { copyText(copyCommands, meta.localCmd); });

    var editBtn = editorBar.querySelector('.lab-edit-btn');
    var restoreBtn = editorBar.querySelector('.lab-restore-btn');
    var copyEdit = editorBar.querySelector('.lab-copy-edit');
    var edits = {};
    var activeFile;
    var lineEls = [];
    var editing = false;

    function selectFile(file) {
      if (activeFile === file) return;
      activeFile = file;
      filePicker.value = file;
      textarea.value = edits[file] ?? sources[file];
      textarea.setAttribute('aria-label', 'Edit ' + file);
      lineEls = sources[file].split('\n').map(function (line, index) {
        var row = document.createElement('div');
        row.className = 'lab-line';
        var number = document.createElement('span');
        number.className = 'lab-ln';
        number.textContent = index + 1;
        number.setAttribute('aria-hidden', 'true');
        var content = document.createElement('span');
        content.className = 'lab-lt';
        content.textContent = line || ' ';
        row.append(number, content);
        return row;
      });
      codeViewer.replaceChildren(...lineEls);
    }

    function setEditMode(on) {
      editing = on;
      codeViewer.hidden = on;
      textarea.hidden = !on;
      editHelp.hidden = !on;
      restoreBtn.hidden = !on;
      copyEdit.hidden = !on;
      editBtn.textContent = on ? 'Watch mode' : 'Edit code';
      if (on) {
        stop();
        textarea.focus();
      }
    }

    selectFile(primaryFile);
    editBtn.addEventListener('click', function () { setEditMode(!editing); });
    textarea.addEventListener('input', function () { edits[activeFile] = textarea.value; });
    filePicker.addEventListener('change', function () { selectFile(filePicker.value); });
    copyEdit.addEventListener('click', function () { copyText(copyEdit, textarea.value); });
    restoreBtn.addEventListener('click', function () {
      delete edits[activeFile];
      textarea.value = sources[activeFile];
      textarea.focus();
    });

    // Isolate SVG <style> keyframes and #arrow IDs per example via Shadow DOM.
    var shadow = view.attachShadow({ mode: 'open' });
    shadow.innerHTML =
      '<style>:host{display:block}svg{width:100%;height:auto;display:block;max-height:50vh}:host(.enlarged) svg{max-height:none;min-width:860px}</style>' +
      svgMarkup;

    var svg = shadow.querySelector('svg');
    if (!svg) return;
    svg.setAttribute('aria-hidden', 'true');
    root.hidden = false;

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
      selectFile(step[7] || primaryFile);
      highlightLine(step[6]);

      var snapshot = landed ? step : steps[i - 1];
      var values = snapshot ? snapshot[5] : [];
      stateEl.replaceChildren.apply(stateEl, values.map(function (val) {
        var item = document.createElement('span');
        item.textContent = val;
        if (landed && (step[9] || []).some(function (label) { return val.startsWith(label + ' · '); })) {
          item.className = 'changed';
        }
        return item;
      }));
      inputEl.textContent = snapshot ? snapshot[8] || '' : '';
      outputEl.textContent = snapshot ? snapshot[3] : '';
      inputEl.parentElement.hidden = inputEl.textContent === '';
      outputEl.parentElement.hidden = outputEl.textContent === '';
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
    reset.addEventListener('click', function () {
      commandPanel.open = false;
      index = -1;
      go(0);
    });
    seek.addEventListener('input', function () { go(Number(seek.value)); });

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        if (entries[0] && !entries[0].isIntersecting && job) stop();
      }, { threshold: 0.05 }).observe(root);
    }

    root.addEventListener('keydown', function (e) {
      if (editing) return;
      var tag = e.target && e.target.tagName;
      if (tag === 'TEXTAREA' || tag === 'INPUT' || tag === 'SELECT') return;
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(Math.max(0, index - 1)); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); go(Math.min(ends.length - 1, index + 1)); }
      else if (e.key === ' ' && tag !== 'BUTTON' && tag !== 'SUMMARY' && tag !== 'A') {
        e.preventDefault();
        play.click();
      }
    });

    go(0);

    // Replace the primary static preview only after playback initializes.
    // Leave secondary source snippets (for example, training/Course.java) readable.
    var preceding = root.previousElementSibling;
    while (preceding && preceding.tagName !== 'H3') {
      var code = preceding.matches('pre, .code-wrap') && preceding.querySelector('code.language-java');
      if (code && code.textContent.trim() === sources[primaryFile].trim()) preceding.hidden = true;
      preceding = preceding.previousElementSibling;
    }
  });
})();
