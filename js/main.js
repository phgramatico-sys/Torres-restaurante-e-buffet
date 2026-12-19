/* ==========================================================
   Torres Restaurante e Buffet — scripts do site
   ========================================================== */
(function () {
  "use strict";
  document.documentElement.classList.add("js");

  // Número do WhatsApp (DDI + DDD + número, só dígitos). Edite aqui se mudar.
  var WHATSAPP = "5511925866627";

  /* ---------- Menu mobile ---------- */
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      toggle.setAttribute("aria-label", open ? "Abrir menu" : "Fechar menu");
      nav.classList.toggle("is-open", !open);
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        toggle.setAttribute("aria-expanded", "false");
        nav.classList.remove("is-open");
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        toggle.setAttribute("aria-expanded", "false");
        nav.classList.remove("is-open");
        toggle.focus();
      }
    });
  }

  /* ---------- Ano no rodapé ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* ---------- Animação ao rolar ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ---------- Contagem regressiva (Ceia de Natal) ---------- */
  var cd = document.querySelector("[data-countdown]");
  if (cd) {
    var alvo = new Date(cd.getAttribute("data-countdown")).getTime();
    var pad = function (n) { return String(n).padStart(2, "0"); };
    var tick = function () {
      var diff = alvo - Date.now();
      if (diff <= 0) {
        cd.innerHTML = "<p><strong>É hoje! Boas festas! 🎄</strong></p>";
        return;
      }
      var d = Math.floor(diff / 864e5);
      var h = Math.floor((diff % 864e5) / 36e5);
      var m = Math.floor((diff % 36e5) / 6e4);
      var s = Math.floor((diff % 6e4) / 1e3);
      cd.querySelector("[data-d]").textContent = d;
      cd.querySelector("[data-h]").textContent = pad(h);
      cd.querySelector("[data-m]").textContent = pad(m);
      cd.querySelector("[data-s]").textContent = pad(s);
      setTimeout(tick, 1000);
    };
    tick();
  }

  /* ---------- Formulário de contato / reserva ---------- */
  var form = document.getElementById("form-contato");
  if (!form) return;

  var tel = form.querySelector("#telefone");
  tel.addEventListener("input", function () {
    var v = tel.value.replace(/\D/g, "").slice(0, 11);
    if (v.length > 10) v = v.replace(/^(\d{2})(\d{5})(\d{0,4}).*/, "($1) $2-$3");
    else if (v.length > 6) v = v.replace(/^(\d{2})(\d{4})(\d{0,4}).*/, "($1) $2-$3");
    else if (v.length > 2) v = v.replace(/^(\d{2})(\d{0,5})/, "($1) $2");
    else if (v.length > 0) v = v.replace(/^(\d*)/, "($1");
    tel.value = v;
  });

  // Data mínima = hoje
  var dataEl = form.querySelector("#data");
  if (dataEl) {
    var hoje = new Date();
    hoje.setMinutes(hoje.getMinutes() - hoje.getTimezoneOffset());
    dataEl.min = hoje.toISOString().slice(0, 10);
  }

  // Pré-seleciona o assunto via URL (?assunto=ceia)
  var params = new URLSearchParams(window.location.search);
  var assuntoUrl = params.get("assunto");
  if (assuntoUrl) {
    var sel = form.querySelector("#assunto");
    var opt = sel.querySelector('option[value="' + assuntoUrl + '"]');
    if (opt) sel.value = assuntoUrl;
  }

  var regras = {
    nome: function (v) { return v.trim().length >= 3 || "Informe seu nome (mínimo 3 letras)."; },
    telefone: function (v) {
      var n = v.replace(/\D/g, "");
      return (n.length === 10 || n.length === 11) || "Informe um telefone com DDD.";
    },
    email: function (v) {
      return v.trim() === "" || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || "E-mail inválido.";
    },
    assunto: function (v) { return v !== "" || "Escolha o assunto."; },
    pessoas: function (v) {
      if (v === "") return true;
      var n = Number(v);
      return (Number.isInteger(n) && n >= 1 && n <= 500) || "Informe entre 1 e 500 pessoas.";
    },
    mensagem: function (v) { return v.trim().length <= 1000 || "Máximo de 1000 caracteres."; },
    consentimento: function (_, el) { return el.checked || "É preciso aceitar para enviar."; }
  };

  function validar(campo) {
    var el = form.elements[campo];
    var res = regras[campo](el.value, el);
    var wrap = el.closest(".field") || el.closest(".checkbox").parentElement;
    var err = wrap.querySelector(".error");
    var ok = res === true;
    wrap.classList.toggle("is-invalid", !ok);
    el.setAttribute("aria-invalid", String(!ok));
    if (err) err.textContent = ok ? "" : res;
    return ok;
  }

  Object.keys(regras).forEach(function (campo) {
    var el = form.elements[campo];
    el.addEventListener("blur", function () { validar(campo); });
    el.addEventListener("change", function () { validar(campo); });
  });

  var status = document.getElementById("form-status");

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    status.className = "form-status";
    status.textContent = "";

    // Anti-spam: campo invisível preenchido = robô
    if (form.elements.site && form.elements.site.value) return;

    var primeiroErro = null;
    Object.keys(regras).forEach(function (campo) {
      if (!validar(campo) && !primeiroErro) primeiroErro = form.elements[campo];
    });
    if (primeiroErro) {
      status.className = "form-status is-error";
      status.textContent = "Confira os campos destacados.";
      primeiroErro.focus();
      return;
    }

    var f = form.elements;
    var assuntoTxt = f.assunto.options[f.assunto.selectedIndex].text;
    var dataFmt = f.data.value ? f.data.value.split("-").reverse().join("/") : "";
    var linhas = [
      "Olá, Torres! Vim pelo site.",
      "",
      "*Assunto:* " + assuntoTxt,
      "*Nome:* " + f.nome.value.trim(),
      "*Telefone:* " + f.telefone.value
    ];
    if (f.email.value.trim()) linhas.push("*E-mail:* " + f.email.value.trim());
    if (dataFmt) linhas.push("*Data:* " + dataFmt);
    if (f.pessoas.value) linhas.push("*Pessoas:* " + f.pessoas.value);
    if (f.mensagem.value.trim()) linhas.push("", f.mensagem.value.trim());

    var url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(linhas.join("\n"));

    status.className = "form-status is-ok";
    status.innerHTML = "Tudo certo! Abrindo o WhatsApp com sua mensagem pronta. " +
      'Se não abrir, <a href="' + url + '" target="_blank" rel="noopener">toque aqui</a>.';

    window.open(url, "_blank", "noopener");
    form.reset();
  });

  // Exposto para os testes automatizados
  window.__torresValidar = regras;
})();
