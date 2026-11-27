/* Shared header/footer HTML injected into every page */
/* Call injectLayout(root, activePage) where root = '' | '../' | '../../' */

function injectLayout(root, activePage) {
  const header = `
<header id="hdr">
  <div class="wrap nav">
    <a class="logo-wrap" href="${root}index.html">
      <img src="${root}SELARA_PLASTIC_dark.svg" alt="SELARA | PLASTIC" style="height:36px">
    </a>
    <nav class="nav-links">
      <div class="nav-drop">
        <span class="nav-drop-trigger" data-i18n="nav.procedures">Процедуры
          <svg viewBox="0 0 12 12"><polyline points="2,4 6,8 10,4" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </span>
        <div class="nav-drop-menu">
          <span class="dm-label" data-i18n="nav.face">Лицо</span>
          <a href="${root}procedures/rhinoplasty/"  data-i18n="nav.rhino">Ринопластика</a>
          <a href="${root}procedures/blepharoplasty/" data-i18n="nav.bleph">Блефаропластика</a>
          <a href="${root}procedures/face-lift/"    data-i18n="nav.facelift">Лифтинг лица</a>
          <span class="dm-label" data-i18n="nav.bust">Грудь</span>
          <a href="${root}procedures/mammoplasty/"  data-i18n="nav.mammo">Маммопластика</a>
          <a href="${root}procedures/mastopexy/"    data-i18n="nav.mastopexy">Мастопексия</a>
          <span class="dm-label" data-i18n="nav.body">Тело</span>
          <a href="${root}procedures/liposuction/"  data-i18n="nav.lipo">Липосакция</a>
          <a href="${root}procedures/abdominoplasty/" data-i18n="nav.abdo">Абдоминопластика</a>
          <a href="${root}procedures/bbl/"          data-i18n="nav.bbl">Brazilian Butt Lift</a>
          <a href="${root}procedures/mommy-makeover/" data-i18n="nav.mommy">Mommy Makeover</a>
        </div>
      </div>
      <a href="${root}index.html#results" data-i18n="nav.results">До и После</a>
      <a href="${root}about/"             data-i18n="nav.about">О клинике</a>
      <a href="${root}blog/"              data-i18n="nav.blog">Блог</a>
    </nav>
    <div class="nav-right">
      <div class="lang-toggle">
        <button class="lang-btn" onclick="setLang('ru')">RU</button>
        <button class="lang-btn" onclick="setLang('en')">EN</button>
      </div>
      <button class="city-pill" data-i18n="nav.city">Тбилиси ⌄</button>
      <a class="btn-primary" href="${root}index.html#consult" data-i18n="nav.cta">Консультация →</a>
    </div>
    <div class="mob-menu"><span></span><span></span><span></span></div>
  </div>
</header>`

  const footer = `
<footer>
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img src="${root}SELARA_PLASTIC_white.svg" alt="SELARA | PLASTIC" class="footer-logo">
        <p class="footer-tagline" data-i18n="footer.tagline">Пластическая хирургия нового поколения. Тбилиси, Грузия.</p>
      </div>
      <div class="footer-col">
        <h4 data-i18n="footer.d2.h">Лицо</h4>
        <a href="${root}procedures/rhinoplasty/"    data-i18n="nav.rhino">Ринопластика</a>
        <a href="${root}procedures/blepharoplasty/" data-i18n="nav.bleph">Блефаропластика</a>
        <a href="${root}procedures/face-lift/"      data-i18n="nav.facelift">Лифтинг лица</a>
      </div>
      <div class="footer-col">
        <h4 data-i18n="footer.d3.h">Тело и грудь</h4>
        <a href="${root}procedures/mammoplasty/"    data-i18n="nav.mammo">Маммопластика</a>
        <a href="${root}procedures/liposuction/"    data-i18n="nav.lipo">Липосакция</a>
        <a href="${root}procedures/abdominoplasty/" data-i18n="nav.abdo">Абдоминопластика</a>
        <a href="${root}procedures/bbl/"            data-i18n="nav.bbl">BBL</a>
        <a href="${root}procedures/mommy-makeover/" data-i18n="nav.mommy">Mommy Makeover</a>
      </div>
      <div class="footer-col">
        <h4 data-i18n="footer.d4.h">Клиника</h4>
        <a href="${root}about/"              data-i18n="footer.about">О клинике</a>
        <a href="${root}index.html#process"  data-i18n="footer.how">Как мы работаем</a>
        <a href="${root}index.html#reviews"  data-i18n="footer.reviews">Отзывы</a>
        <a href="${root}blog/"               data-i18n="footer.blog">Блог</a>
        <a href="${root}index.html#consult"  data-i18n="footer.contact">Контакты</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span class="footer-copy" data-i18n="footer.copy">© 2026 SELARA | PLASTIC. Тбилиси, Грузия.</span>
      <p class="footer-disclaimer" data-i18n="footer.disclaimer">Информация на сайте носит ознакомительный характер и не является медицинской рекомендацией. Проконсультируйтесь с сертифицированным хирургом перед принятием решения. Результаты индивидуальны.</p>
    </div>
  </div>
</footer>`

  document.getElementById('site-header').outerHTML = header
  document.getElementById('site-footer').outerHTML = footer
}
