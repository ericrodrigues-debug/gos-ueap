/* =====================================================
   GOS UEAP - Scripts essenciais
   ===================================================== */
(function () {
  'use strict';

  const isMobile = function () { return window.innerWidth < 1024; };

  const navToggle = document.querySelector('.nav-toggle');
  const mainNav = document.querySelector('.main-nav');

  // ----- Helpers -----
  function closeMobileMenu() {
    if (!mainNav) return;
    mainNav.classList.remove('is-open');
    if (navToggle) {
      navToggle.classList.remove('is-open');
      navToggle.setAttribute('aria-expanded', 'false');
    }
    document.body.style.overflow = '';
  }

  function closeAllSubmenus() {
    document.querySelectorAll('.has-submenu.is-open').forEach(function (item) {
      item.classList.remove('is-open');
      const btn = item.querySelector(':scope > button');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    });
  }

  // ----- Menu mobile (hamburger) -----
  if (navToggle && mainNav) {
    navToggle.addEventListener('click', function (e) {
      e.stopPropagation();
      const isOpen = mainNav.classList.toggle('is-open');
      navToggle.classList.toggle('is-open', isOpen);
      navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      document.body.style.overflow = (isOpen && isMobile()) ? 'hidden' : '';
      if (!isOpen) closeAllSubmenus();
    });

    window.addEventListener('resize', function () {
      if (!isMobile()) {
        closeMobileMenu();
        closeAllSubmenus();
      }
    });
  }

  // ----- Submenus (dropdown) — click toggle -----
  document.querySelectorAll('.has-submenu > button').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      const parent = btn.parentElement;
      const wasOpen = parent.classList.contains('is-open');

      // Fecha outros submenus no mesmo nível
      const siblings = parent.parentElement
        ? parent.parentElement.querySelectorAll(':scope > .has-submenu.is-open')
        : [];
      siblings.forEach(function (item) {
        if (item !== parent) {
          item.classList.remove('is-open');
          const otherBtn = item.querySelector(':scope > button');
          if (otherBtn) otherBtn.setAttribute('aria-expanded', 'false');
        }
      });

      parent.classList.toggle('is-open', !wasOpen);
      btn.setAttribute('aria-expanded', wasOpen ? 'false' : 'true');
      // Remove o foco do botão para que :focus-within não mantenha o submenu visível
      btn.blur();
    });
  });

  // ----- Fechar tudo ao clicar fora do menu -----
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.has-submenu') && !e.target.closest('.nav-toggle')) {
      closeAllSubmenus();
    }
  });

  // ----- Fechar com tecla Escape -----
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.keyCode === 27) {
      closeAllSubmenus();
      if (isMobile()) closeMobileMenu();
    }
  });

  // ----- Ao clicar em link interno (mobile), fechar drawer -----
  document.querySelectorAll('.main-nav a').forEach(function (link) {
    link.addEventListener('click', function () {
      if (isMobile()) {
        // pequeno atraso para feedback visual
        setTimeout(function () {
          closeMobileMenu();
          closeAllSubmenus();
        }, 120);
      }
    });
  });

  // ----- Accordion -----
  document.querySelectorAll('.accordion-trigger').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const item = btn.parentElement;
      const isOpen = item.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
  });

  // ----- Ano dinâmico no rodapé -----
  document.querySelectorAll('[data-current-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // ----- Marcar link ativo na navegação (SEM auto-abrir submenu) -----
  const path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.main-nav a, .submenu a').forEach(function (a) {
    const href = a.getAttribute('href');
    if (href === path) {
      a.classList.add('is-active');
      const submenu = a.closest('.submenu');
      if (submenu) {
        const parent = submenu.parentElement;
        const trigger = parent.querySelector(':scope > button');
        if (trigger) trigger.classList.add('is-active');
      }
    }
  });

  // ----- Filtro tabela (alunos, docentes) -----
  const filterInput = document.querySelector('[data-filter-target]');
  if (filterInput) {
    const targetSel = filterInput.dataset.filterTarget;
    const linhaSelect = document.querySelector('[data-filter-linha]');
    const orientadorSelect = document.querySelector('[data-filter-orientador]');

    function applyFilter() {
      const term = (filterInput.value || '').toLowerCase().trim();
      const linha = linhaSelect ? linhaSelect.value : '';
      const orientador = orientadorSelect ? orientadorSelect.value : '';
      const rows = document.querySelectorAll(targetSel + ' tbody tr');
      let visible = 0;
      rows.forEach(function (row) {
        const text = row.textContent.toLowerCase();
        const rowLinha = row.dataset.linha || '';
        const rowOrientador = row.dataset.orientador || '';
        const matchesText = !term || text.includes(term);
        const matchesLinha = !linha || rowLinha === linha;
        const matchesOrientador = !orientador || rowOrientador === orientador;
        const show = matchesText && matchesLinha && matchesOrientador;
        row.style.display = show ? '' : 'none';
        if (show) visible++;
      });
      const counter = document.querySelector('[data-filter-count]');
      if (counter) counter.textContent = visible;
    }

    filterInput.addEventListener('input', applyFilter);
    if (linhaSelect) linhaSelect.addEventListener('change', applyFilter);
    if (orientadorSelect) orientadorSelect.addEventListener('change', applyFilter);
  }

  // ----- Smooth scroll para âncoras internas -----
  document.querySelectorAll('a[href^="#"]:not([href="#"])').forEach(function (link) {
    link.addEventListener('click', function (e) {
      const target = document.querySelector(link.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });
})();
