/* AI House Design — video tool pages (tools-v1.js)
   Client-side behaviour for the four tool landing pages. Everything runs in
   the visitor's browser: uploads are read with FileReader and never leave
   the page, option pickers change real state, and the Generate button shows
   an honest preview. There is no AI backend behind these pages yet: the
   status line says so in plain words, and no fake "generated" result is
   ever shown for a visitor's own photo. */

(function () {
  'use strict';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---- Option pickers: single-select button groups ---- */
  $all('[data-opt-group]').forEach(function (group) {
    var buttons = $all('.opt-btn', group);
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        buttons.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
        btn.setAttribute('aria-pressed', 'true');
        group.setAttribute('data-value', btn.getAttribute('data-value') || btn.textContent.trim());
        var summary = document.querySelector('[data-summary-for="' + group.getAttribute('data-opt-group') + '"]');
        if (summary) { summary.textContent = btn.textContent.trim(); }
      });
    });
  });

  /* ---- Tabs (Design / Edit, Transition / Drone) ---- */
  $all('[data-tabs]').forEach(function (tabs) {
    var buttons = $all('[data-tab-btn]', tabs);
    var scope = tabs.closest('[data-tool-panel]') || document;
    var panels = $all('[data-tab-panel]', scope);
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        buttons.forEach(function (b) { b.setAttribute('aria-selected', 'false'); });
        btn.setAttribute('aria-selected', 'true');
        panels.forEach(function (p) { p.hidden = p.getAttribute('data-tab-panel') !== btn.getAttribute('data-tab-btn'); });
      });
    });
  });

  /* ---- Upload: preview the visitor's own photo locally ---- */
  $all('[data-upload]').forEach(function (input) {
    var target = document.querySelector(input.getAttribute('data-upload'));
    var status = document.querySelector(input.getAttribute('data-status') || '[data-upload-status]');
    input.addEventListener('change', function () {
      var file = input.files && input.files[0];
      if (!file) { return; }
      if (!/^image\//.test(file.type)) {
        if (status) { status.textContent = 'That file is not an image. Please choose a JPG, PNG or WebP photo.'; }
        return;
      }
      var reader = new FileReader();
      reader.onload = function (e) {
        if (target) { target.src = e.target.result; target.hidden = false; }
        var gen = document.querySelector('[data-generate]');
        if (gen) { gen.disabled = false; }
        if (status) { status.textContent = 'Photo loaded — it stays in your browser and is not uploaded anywhere. Choose your options, then press Generate preview.'; }
      };
      reader.readAsDataURL(file);
    });
  });

  /* ---- Before / after drag slider ---- */
  $all('[data-ba-slider]').forEach(function (slider) {
    var after = $('.ba-after', slider);
    var handle = $('.ba-handle', slider);
    var range = slider.parentElement ? slider.parentElement.querySelector('[data-ba-range]') : null;
    var setPos = function (pct) {
      pct = Math.max(0, Math.min(100, pct));
      if (after) { after.style.clipPath = 'inset(0 0 0 ' + pct + '%)'; }
      if (handle) { handle.style.left = pct + '%'; }
      if (range && range.value !== String(Math.round(pct))) { range.value = Math.round(pct); }
    };
    var fromEvent = function (ev) {
      var rect = slider.getBoundingClientRect();
      var x = (ev.touches ? ev.touches[0].clientX : ev.clientX) - rect.left;
      setPos((x / rect.width) * 100);
    };
    slider.addEventListener('pointerdown', function (ev) {
      ev.preventDefault();
      slider.classList.add('dragging');
      fromEvent(ev);
      var move = function (e) { fromEvent(e); };
      var up = function () { slider.classList.remove('dragging'); window.removeEventListener('pointermove', move); window.removeEventListener('pointerup', up); };
      window.addEventListener('pointermove', move);
      window.addEventListener('pointerup', up);
    });
    if (range) { range.addEventListener('input', function () { setPos(Number(range.value)); }); }
    setPos(50);
  });

  /* ---- Generate preview (honest demo): crossfade to the example result ---- */
  $all('[data-generate]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var panel = btn.closest('[data-tool-panel]') || document;
      var status = document.querySelector(btn.getAttribute('data-status') || '[data-generate-status]');
      var preview = document.querySelector(btn.getAttribute('data-preview') || '[data-result-preview]');
      var uploaded = panel.querySelector('[data-uploaded-preview]');
      var example = preview ? preview.querySelector('[data-example-after]') : null;
      btn.disabled = true;
      btn.textContent = 'Preparing preview…';
      setTimeout(function () {
        btn.disabled = false;
        btn.textContent = btn.getAttribute('data-label') || 'Generate preview';
        if (preview) { preview.hidden = false; preview.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
        if (status) {
          status.innerHTML = '<strong>Preview only.</strong> ' +
            'This page has no AI backend yet, so nothing was generated from your photo. ' +
            'The result shown is the worked example for this tool — the same layout you will get ' +
            'once the live photo tool is connected. Your photo, if you uploaded one, stayed in your browser.';
        }
        if (example) { example.style.opacity = '1'; }
        if (uploaded) { uploaded.style.opacity = '0.25'; }
      }, 700);
    });
  });

  /* ---- Choose an image / Choose a room type modals ---- */
  $all('[data-open-modal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = document.getElementById(btn.getAttribute('data-open-modal'));
      if (dlg && dlg.showModal) { dlg.showModal(); }
    });
  });
  $all('[data-close-modal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var dlg = btn.closest('dialog');
      if (dlg) { dlg.close(); }
    });
  });
  $all('[data-pick-image]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var src = btn.getAttribute('data-pick-image');
      var alt = btn.getAttribute('data-pick-alt') || 'Chosen example photo';
      var target = document.querySelector('[data-chosen-image]');
      if (target) { target.src = src; target.alt = alt; target.hidden = false; }
      var status = document.querySelector('[data-upload-status]');
      if (status) { status.textContent = 'Example photo chosen: ' + alt + '. You can still upload your own photo instead.'; }
      var dlg = btn.closest('dialog');
      if (dlg) { dlg.close(); }
      var gen = document.querySelector('[data-generate]');
      if (gen) { gen.disabled = false; }
    });
  });
  $all('[data-pick-room]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var room = btn.getAttribute('data-pick-room');
      $all('[data-pick-room]').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      btn.setAttribute('aria-pressed', 'true');
      var out = document.querySelector('[data-room-output]');
      if (out) { out.textContent = room; }
      var dlg = btn.closest('dialog');
      if (dlg) { dlg.close(); }
    });
  });

  /* ---- Virtual tour preview: canvas Ken Burns animation ---- */
  var tour = document.querySelector('[data-tour]');
  if (tour) {
    var canvas = tour.querySelector('[data-tour-canvas]');
    var ctx = canvas && canvas.getContext('2d');
    var beforeImg = new Image();
    var afterImg = new Image();
    var loaded = 0;
    var playing = false;
    var raf = null;
    var startAt = 0;
    var recorder = null;
    var chunks = [];
    var motion = 'push';
    var duration = 8;
    var mode = 'transition';
    var dayNight = false;
    var status = tour.querySelector('[data-tour-status]');
    var playBtn = tour.querySelector('[data-tour-play]');
    var recBtn = tour.querySelector('[data-tour-record]');

    beforeImg.src = tour.getAttribute('data-before-src');
    afterImg.src = tour.getAttribute('data-after-src');
    [beforeImg, afterImg].forEach(function (img) {
      img.onload = function () {
        loaded += 1;
        if (loaded === 2 && playBtn) { playBtn.disabled = false; drawFrame(0); }
      };
      img.onerror = function () { if (status) { status.textContent = 'Example photos could not be loaded. Check your connection and try again.'; } };
    });

    function smooth(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
    function drawFrame(t) {
      if (!ctx) { return; }
      var w = canvas.width, h = canvas.height;
      var progress = Math.min(1, t / duration);
      var eased = smooth(progress);
      var zoom = 1 + 0.18 * eased;
      var panX = 0, panY = 0;
      if (motion === 'push') { zoom = 1 + 0.25 * eased; }
      else if (motion === 'pull') { zoom = 1.25 - 0.25 * eased; }
      else if (motion === 'pan' || motion === 'pan-right') { panX = -w * 0.06 * eased; }
      else if (motion === 'pan-left') { panX = w * 0.06 * eased; }
      else if (motion === 'move-up') { panY = h * 0.06 * eased; }
      else if (motion === 'move-down') { panY = -h * 0.06 * eased; }
      else if (motion === 'push-left') { zoom = 1 + 0.2 * eased; panX = w * 0.05 * eased; }
      else if (motion === 'push-right') { zoom = 1 + 0.2 * eased; panX = -w * 0.05 * eased; }
      ctx.fillStyle = '#111';
      ctx.fillRect(0, 0, w, h);
      var draw = function (img, alpha) {
        var iw = w * zoom, ih = h * zoom;
        ctx.globalAlpha = alpha;
        ctx.drawImage(img, (w - iw) / 2 + panX, (h - ih) / 2 + panY, iw, ih);
        ctx.globalAlpha = 1;
      };
      if (mode === 'transition') {
        var fade = smooth((progress - 0.45) / 0.2);
        draw(beforeImg, 1);
        if (fade > 0) { draw(afterImg, fade); }
      } else {
        draw(beforeImg, 1);
      }
      if (dayNight) {
        var night = Math.sin(progress * Math.PI);
        ctx.fillStyle = 'rgba(10, 20, 60, ' + (0.35 * night).toFixed(3) + ')';
        ctx.fillRect(0, 0, w, h);
      }
    }
    function tick(now) {
      if (!playing) { return; }
      var t = (now - startAt) / 1000;
      if (t >= duration) { drawFrame(duration); stopTour(); return; }
      drawFrame(t);
      raf = requestAnimationFrame(tick);
    }
    function stopTour() {
      playing = false;
      if (raf) { cancelAnimationFrame(raf); raf = null; }
      if (playBtn) { playBtn.textContent = 'Play preview'; }
      if (status) { status.textContent = 'Preview finished. This is a silent in-browser preview of the example photos — no video file was created and nothing was uploaded.'; }
    }
    if (playBtn) {
      playBtn.addEventListener('click', function () {
        if (playing) { stopTour(); return; }
        playing = true;
        startAt = performance.now();
        playBtn.textContent = 'Stop preview';
        if (status) { status.textContent = 'Playing preview… ' + motion + ', ' + duration + ' seconds, ' + mode + ' mode.'; }
        raf = requestAnimationFrame(tick);
      });
    }
    $all('[data-tour-motion]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () { motion = sel.value; drawFrame(0); });
    });
    $all('[data-tour-duration]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () { duration = Number(sel.value); });
    });
    $all('[data-tour-mode]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () { mode = sel.value; drawFrame(0); });
    });
    $all('[data-tour-daynight]', tour).forEach(function (box) {
      box.addEventListener('change', function () { dayNight = box.checked; drawFrame(0); });
    });
    $all('[data-tour-framing]', tour).forEach(function (sel) {
      sel.addEventListener('change', function () {
        if (sel.value === 'portrait') { canvas.width = 720; canvas.height = 1280; }
        else { canvas.width = 1280; canvas.height = 720; }
        drawFrame(0);
      });
    });
    if (recBtn) {
      var supported = !!(canvas.captureStream && window.MediaRecorder);
      recBtn.disabled = !supported;
      if (!supported) { recBtn.title = 'Video recording is not supported in this browser.'; }
      recBtn.addEventListener('click', function () {
        if (!supported) { return; }
        chunks = [];
        var stream = canvas.captureStream(30);
        recorder = new MediaRecorder(stream, { mimeType: 'video/webm' });
        recorder.ondataavailable = function (e) { if (e.data.size) { chunks.push(e.data); } };
        recorder.onstop = function () {
          var blob = new Blob(chunks, { type: 'video/webm' });
          var a = document.createElement('a');
          a.href = URL.createObjectURL(blob);
          a.download = 'room-tour-preview.webm';
          a.click();
          if (status) { status.textContent = 'Preview video downloaded as room-tour-preview.webm. It is the example animation, recorded in your browser.'; }
        };
        recorder.start();
        playing = true;
        startAt = performance.now();
        if (status) { status.textContent = 'Recording preview… the download will start when the animation finishes.'; }
        raf = requestAnimationFrame(function (now) {
          var end = function (n) {
            var t = (n - startAt) / 1000;
            if (t >= duration) { drawFrame(duration); if (recorder && recorder.state !== 'inactive') { recorder.stop(); } playing = false; if (playBtn) { playBtn.textContent = 'Play preview'; } return; }
            drawFrame(t);
            raf = requestAnimationFrame(end);
          };
          end(now);
        });
      });
    }
  }
  /* ---- Workbench additions (Dec 2026 rebuild): prompt composition,
     control sync, upload bridging, trigger buttons, example reveal.
     These are generic: the site_section.html workbench drives the existing
     Pollinations photo form (#photoForm) and the existing room-animation
     editor ([data-room-*]) through data attributes, so no page needs its
     own script. ---- */

  /* Prompt composition: a form with [data-prompt-template] keeps its
     [data-prompt-target] textarea in sync with the option pickers until
     the visitor edits the text by hand. Placeholders are {room}, {style},
     {mode} and any other [data-opt-group] id. */
  function collectPromptValues(root) {
    var values = {};
    $all('[data-opt-group]', root).forEach(function (group) {
      var pressed = group.querySelector('.opt-btn[aria-pressed="true"]');
      var value = group.getAttribute('data-value') || (pressed && (pressed.getAttribute('data-value') || pressed.textContent.trim()));
      if (value) { values[group.getAttribute('data-opt-group')] = value; }
    });
    var room = root.querySelector('[data-room-output]');
    if (room) { values.room = room.textContent.trim(); }
    $all('[data-prompt-key]', root).forEach(function (el) {
      values[el.getAttribute('data-prompt-key')] = el.type === 'checkbox' ? String(el.checked) : el.value;
    });
    /* Friendly aliases so templates can write {mode} instead of
       {design-mode}, {style} instead of {design-style}, and so on. */
    var aliases = { mode: ['design-mode', 'edit-mode'], style: ['design-style'],
      type: ['cabinet-type', 'space-type'], color: ['cabinet-color'],
      transition: ['transition-type'], duration: ['duration'],
      aspect: ['aspect', 'aspect-drone'], motion: ['drone-motion'] };
    Object.keys(aliases).forEach(function (key) {
      if (values[key]) { return; }
      aliases[key].forEach(function (alt) { if (values[alt]) { values[key] = values[alt]; } });
    });
    return values;
  }
  $all('[data-prompt-template]').forEach(function (form) {
    var target = form.querySelector('[data-prompt-target]');
    if (!target) { return; }
    var template = form.getAttribute('data-prompt-template');
    var userEdited = false;
    target.addEventListener('input', function () { userEdited = true; });
    var update = function () {
      if (userEdited) { return; }
      var values = collectPromptValues(form);
      target.value = template.replace(/\{([a-z0-9_-]+)\}/gi, function (m, key) {
        return Object.prototype.hasOwnProperty.call(values, key) ? values[key] : m;
      });
    };
    form.addEventListener('click', function (ev) {
      if (ev.target.closest('[data-opt-group] .opt-btn, [data-pick-room]')) { setTimeout(update, 0); }
    });
    form.addEventListener('change', function () { setTimeout(update, 0); });
    update();
  });

  /* Control sync: an option button inside [data-sync-select="..."] also
     sets that control (a <select> or checkbox in the existing editor) to
     the button's data-sync-value and fires a change event. */
  $all('[data-sync-select]').forEach(function (group) {
    var apply = function (btn) {
      var target = document.querySelector(group.getAttribute('data-sync-select'));
      if (!target) { return; }
      var value = btn.getAttribute('data-sync-value');
      if (value === null || value === undefined) { value = btn.getAttribute('data-value') || btn.textContent.trim(); }
      if (target.type === 'checkbox') { target.checked = (value === 'true' || value === 'on'); }
      else { target.value = value; }
      target.dispatchEvent(new Event('change', { bubbles: true }));
    };
    $all('.opt-btn', group).forEach(function (btn) {
      btn.addEventListener('click', function () { apply(btn); });
    });
    var pressed = group.querySelector('.opt-btn[aria-pressed="true"]');
    if (pressed) { apply(pressed); }
  });

  /* Select sync: a <select> with [data-sync-select] also sets that
     control (e.g. the tour panel's Resolution select sets the existing
     animation editor's quality select). data-sync-values is an optional
     JSON map from this select's value to the target's value. */
  $all('select[data-sync-select]').forEach(function (sel) {
    var map = {};
    try { map = JSON.parse(sel.getAttribute('data-sync-values') || '{}'); } catch (e) { map = {}; }
    sel.addEventListener('change', function () {
      var target = document.querySelector(sel.getAttribute('data-sync-select'));
      if (!target) { return; }
      target.value = Object.prototype.hasOwnProperty.call(map, sel.value) ? map[sel.value] : sel.value;
      target.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  /* Tab-button sync: a tab button with [data-sync-select] also sets that
     control (e.g. the tour panel's Transition/Drone tabs set the existing
     animation editor's mode select). */
  $all('[data-tab-btn][data-sync-select]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = document.querySelector(btn.getAttribute('data-sync-select'));
      if (!target) { return; }
      var value = btn.getAttribute('data-sync-value') || btn.getAttribute('data-tab-btn');
      if (target.type === 'checkbox') { target.checked = (value === 'true' || value === 'on'); }
      else { target.value = value; }
      target.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  /* Upload bridging: copy a chosen file into another file input
     (e.g. the workbench upload into the existing animation editor's
     starting-photo input) and fire its change handler. */
  $all('[data-upload-to]').forEach(function (input) {
    input.addEventListener('change', function () {
      var target = document.querySelector(input.getAttribute('data-upload-to'));
      var file = input.files && input.files[0];
      if (!target || !file || !window.DataTransfer) { return; }
      var dt = new DataTransfer();
      dt.items.add(file);
      target.files = dt.files;
      target.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  /* Trigger buttons: click another control (e.g. the editor's Play
     preview button) from the workbench panel. */
  $all('[data-trigger-click]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = document.querySelector(btn.getAttribute('data-trigger-click'));
      if (target) { target.click(); }
    });
  });

  /* Worked-example reveal: unhide the example result figure. */
  $all('[data-show-example]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var panel = btn.closest('[data-tool-panel]') || document;
      var preview = panel.querySelector('[data-result-preview]');
      if (preview) { preview.hidden = false; preview.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
    });
  });
})();
