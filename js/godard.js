/* Radio section: iVoox player on demand, comments and weekly newsletter.
   API is the web address of the Google Apps Script (tools/GODARD.md). While it is empty,
   the page keeps the plain invitation to write by email and shows no forms. */
(function () {
  var API = '';
  var es = document.documentElement.lang === 'es', $ = function (id) { return document.getElementById(id); };
  var T = es ? {
    name: 'Nombre', email: 'Correo', mailc: 'Correo (no se publica)', text: 'Tu comentario o la película que propones', send: 'Enviar', sending: 'Enviando…',
    ok: 'Gracias. Tu comentario aparecerá en cuanto Iyán lo revise.', bad: 'No se ha podido enviar. Prueba otra vez o escribe a hola@iyanrojo.com.',
    nh: 'Una película a la semana, en tu correo', np: 'Un correo por programa, con el resumen y la película de la que se ha hablado.', sub: 'Suscribirme',
    nok: 'Mira tu correo: te he enviado un enlace para confirmar la suscripción.',
    agree: 'Acepto que Iyán Rojo guarde estos datos solo para esto. Puedo pedir que se borren en hola@iyanrojo.com.', title: 'Reproductor del programa en iVoox'
  } : {
    name: 'Name', email: 'Email', mailc: 'Email (not published)', text: 'Your comment, or the film you suggest', send: 'Send', sending: 'Sending…',
    ok: 'Thank you. Your comment will appear once Iyán has read it.', bad: 'It could not be sent. Try again or write to hola@iyanrojo.com.',
    nh: 'One film a week, in your inbox', np: 'One email per programme, in Spanish, with the summary and the film we talked about.', sub: 'Subscribe',
    nok: 'Check your inbox: I have sent you a link to confirm your subscription.',
    agree: 'I agree to Iyán Rojo keeping this data only for this purpose. I can ask for it to be deleted at hola@iyanrojo.com.', title: 'Programme player on iVoox'
  };
  document.querySelectorAll('.gd-player button').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.ivoox.com/player_ej_' + b.parentNode.dataset.id + '_6_1.html?c1=111110';
      f.title = T.title; f.allow = 'autoplay'; b.replaceWith(f);
      if (window.irTrack) irTrack('radio_play', { programme: b.parentNode && location.pathname });
    });
  });
  if (!API) return;
  function form(html, extra, done) {
    var f = document.createElement('form'); f.className = 'gd-form';
    f.innerHTML = html + '<input class="hp" name="web" tabindex="-1" autocomplete="off" aria-hidden="true"><label><input type="checkbox" required> ' + T.agree + '</label><button>' + (extra.tipo === 'alta' ? T.sub : T.send) + '</button><p role="status"></p>';
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var b = f.querySelector('button'), st = f.querySelector('[role=status]'), d = extra;
      new FormData(f).forEach(function (v, k) { d[k] = v; });
      b.disabled = true; st.textContent = T.sending;
      fetch(API, { method: 'POST', body: JSON.stringify(d) }).then(function (r) { return r.json(); }).then(function (r) {
        if (!r.ok) throw 0; f.innerHTML = '<p role="status"></p>'; f.firstChild.textContent = done;
      }).catch(function () { b.disabled = false; st.textContent = T.bad; });
    });
    return f;
  }
  var c = $('gd-comments');
  if (c) {
    c.appendChild(form('<input name="nombre" maxlength="60" required aria-label="' + T.name + '" placeholder="' + T.name + '" autocomplete="name"><input name="correo" type="email" maxlength="200" required aria-label="' + T.mailc + '" placeholder="' + T.mailc + '" autocomplete="email"><textarea name="texto" rows="5" maxlength="2000" required aria-label="' + T.text + '" placeholder="' + T.text + '"></textarea>', { tipo: 'comentario', pagina: c.dataset.slug }, T.ok));
    fetch(API + '?comentarios=' + encodeURIComponent(c.dataset.slug)).then(function (r) { return r.json(); }).then(function (r) {
      (r.list || []).forEach(function (x) {
        var d = document.createElement('div'), n = document.createElement('b'), p = document.createElement('p');
        d.className = 'gd-c'; n.textContent = x.nombre; p.textContent = x.texto; d.append(n, p); c.insertBefore(d, c.lastChild);
      });
    }).catch(function () {});
  }
  var n = $('gd-news');
  if (n) {
    n.parentNode.classList.add('two');
    var h = document.createElement('h2'), p = document.createElement('p'); h.textContent = T.nh; p.textContent = T.np; n.append(h, p);
    n.appendChild(form('<input name="correo" type="email" maxlength="200" required aria-label="' + T.email + '" placeholder="' + T.email + '" autocomplete="email">', { tipo: 'alta' }, T.nok));
  }
})();
