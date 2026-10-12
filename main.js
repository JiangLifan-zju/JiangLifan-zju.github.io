(() => {
  'use strict';
  const root = document.documentElement;
  const search = document.getElementById('paper-search');
  const dialog = document.querySelector('.figure-dialog');
  const papers = [...document.querySelectorAll('.publication')];
  let filter = 'all';
  let lastFigure;
  function applyFilter() {
    const query = search.value.trim().toLocaleLowerCase();
    let count = 0;
    papers.forEach(paper => {
      const visible = (filter === 'all' || paper.dataset.status === filter) && paper.textContent.toLocaleLowerCase().includes(query);
      paper.hidden = !visible;
      if (visible) count++;
    });
    document.querySelector('.empty-state').hidden = count !== 0;
  }
  function setLanguage(language) {
    const chinese = language === 'zh';
    root.lang = chinese ? 'zh-CN' : 'en';
    document.title = chinese ? 'Lifan Jiang | 浙江大学' : 'Lifan Jiang | Zhejiang University';
    document.querySelectorAll('[data-language]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.language === language)));
    search.placeholder = chinese ? '搜索论文' : 'Search papers';
    search.setAttribute('aria-label', chinese ? '搜索论文' : 'Search papers');
    document.querySelector('.close-dialog').setAttribute('aria-label', chinese ? '关闭图片' : 'Close figure');
    document.querySelector('nav').setAttribute('aria-label', chinese ? '主导航' : 'Main navigation');
    document.querySelectorAll('[data-figure]').forEach(a => a.setAttribute('aria-label', (chinese ? '放大论文图：' : 'Enlarge figure: ') + a.dataset.title));
    try { localStorage.setItem('lifan-homepage-language', language); } catch (_) { /* Works without storage. */ }
  }
  const requested = new URLSearchParams(location.search).get('lang');
  let saved;
  try { saved = localStorage.getItem('lifan-homepage-language'); } catch (_) {}
  setLanguage(requested === 'zh' || requested === 'en' ? requested : saved === 'zh' ? 'zh' : 'en');
  document.querySelectorAll('[data-language]').forEach(button => button.addEventListener('click', () => {
    setLanguage(button.dataset.language);
    const url = new URL(location.href);
    url.searchParams.set('lang', button.dataset.language);
    try { history.replaceState(null, '', url); } catch (_) {}
  }));
  document.querySelectorAll('[data-filter]').forEach(button => button.addEventListener('click', () => {
    filter = button.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    applyFilter();
  }));
  search.addEventListener('input', applyFilter);
  document.querySelectorAll('[data-figure]').forEach(a => a.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || typeof dialog.showModal !== 'function') return;
    event.preventDefault();
    lastFigure = a;
    dialog.querySelector('img').src = a.href;
    dialog.querySelector('img').alt = a.querySelector('img').alt;
    document.getElementById('figure-title').textContent = a.dataset.title;
    dialog.showModal();
    document.body.classList.add('modal-open');
  }));
  document.querySelector('.close-dialog').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => {
    document.body.classList.remove('modal-open');
    if (lastFigure) lastFigure.focus({preventScroll:true});
  });
  if ('IntersectionObserver' in window) {
    const navLinks = [...document.querySelectorAll('nav a')];
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) navLinks.forEach(a => {
          if (a.hash === '#' + entry.target.id) a.setAttribute('aria-current', 'location');
          else a.removeAttribute('aria-current');
        });
      });
    }, {rootMargin:'-15% 0px -65% 0px'});
    document.querySelectorAll('main section[id]').forEach(section => observer.observe(section));
  }
})();
