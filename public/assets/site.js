/* ═══════════════════════════════
   SELARA | PLASTIC — shared JS
═══════════════════════════════ */

/* ── i18n translations ── */
const T = {
  ru: {
    "nav.procedures":"Процедуры","nav.results":"До и После","nav.about":"О клинике",
    "nav.process":"Процесс","nav.reviews":"Отзывы","nav.blog":"Блог",
    "nav.city":"Тбилиси ⌄","nav.cta":"Консультация →",
    "nav.face":"Лицо","nav.bust":"Грудь","nav.body":"Тело","nav.combined":"Комплексные",
    "nav.rhino":"Ринопластика","nav.bleph":"Блефаропластика","nav.facelift":"Лифтинг лица",
    "nav.mammo":"Маммопластика","nav.mastopexy":"Мастопексия",
    "nav.lipo":"Липосакция","nav.abdo":"Абдоминопластика",
    "nav.bbl":"Brazilian Butt Lift","nav.mommy":"Mommy Makeover",
    "footer.tagline":"Пластическая хирургия нового поколения. Тбилиси, Грузия.",
    "footer.d1.h":"Направления","footer.d1.complex":"Комплексные программы",
    "footer.d2.h":"Лицо","footer.d3.h":"Тело","footer.d4.h":"Клиника",
    "footer.about":"О клинике","footer.how":"Как мы работаем",
    "footer.reviews":"Отзывы","footer.blog":"Блог","footer.contact":"Контакты",
    "footer.copy":"© 2026 SELARA | PLASTIC. Тбилиси, Грузия.",
    "footer.disclaimer":"Информация на сайте носит ознакомительный характер и не является медицинской рекомендацией. Проконсультируйтесь с сертифицированным хирургом перед принятием решения. Результаты индивидуальны.",
    "form.overline":"Запись","form.h2":"Начните<br>с разговора.",
    "form.desc":"Первая консультация — бесплатно. Хирург изучает ваши цели и рассказывает реалистичный план.",
    "form.p1":"Онлайн или очно в Тбилиси","form.p2":"RU · EN · GEO","form.p3":"Ответ за 2 часа",
    "form.f.name":"Имя","form.f.nameph":"Ваше имя",
    "form.f.phone":"Телефон / WhatsApp",
    "form.f.dir":"Направление","form.f.dirph":"Выберите…",
    "form.f.opt1":"SELARA | FACE — Лицо","form.f.opt2":"SELARA | BUST — Грудь",
    "form.f.opt3":"SELARA | BODY — Тело","form.f.opt4":"Комплексная программа",
    "form.f.opt5":"Не определилась",
    "form.consent":"Даю согласие на обработку персональных данных для организации консультации.",
    "form.submit":"Записаться →","form.sending":"Отправляем…",
    "form.ok":"Заявка принята! Мы свяжемся с вами в течение 2 часов.",
    "form.err.fields":"Пожалуйста, заполните имя и телефон.",
    "form.err.consent":"Необходимо согласие на обработку данных.",
  },
  en: {
    "nav.procedures":"Procedures","nav.results":"Before & After","nav.about":"About",
    "nav.process":"Process","nav.reviews":"Reviews","nav.blog":"Blog",
    "nav.city":"Tbilisi ⌄","nav.cta":"Consultation →",
    "nav.face":"Face","nav.bust":"Breast","nav.body":"Body","nav.combined":"Combined",
    "nav.rhino":"Rhinoplasty","nav.bleph":"Blepharoplasty","nav.facelift":"Face Lift",
    "nav.mammo":"Mammoplasty","nav.mastopexy":"Mastopexy",
    "nav.lipo":"Liposuction","nav.abdo":"Abdominoplasty",
    "nav.bbl":"Brazilian Butt Lift","nav.mommy":"Mommy Makeover",
    "footer.tagline":"Next-generation plastic surgery. Tbilisi, Georgia.",
    "footer.d1.h":"Specialisations","footer.d1.complex":"Combined programmes",
    "footer.d2.h":"Face","footer.d3.h":"Body","footer.d4.h":"Clinic",
    "footer.about":"About","footer.how":"How we work",
    "footer.reviews":"Reviews","footer.blog":"Blog","footer.contact":"Contact",
    "footer.copy":"© 2026 SELARA | PLASTIC. Tbilisi, Georgia.",
    "footer.disclaimer":"The information on this site is for general information only and does not constitute medical advice. Consult a certified surgeon before deciding on surgery. Results are individual.",
    "form.overline":"Book","form.h2":"Start with<br>a conversation.",
    "form.desc":"First consultation is free. The surgeon reviews your goals and outlines a realistic plan.",
    "form.p1":"Online or in person in Tbilisi","form.p2":"RU · EN · GEO","form.p3":"Reply within 2 hours",
    "form.f.name":"Name","form.f.nameph":"Your name",
    "form.f.phone":"Phone / WhatsApp",
    "form.f.dir":"Specialisation","form.f.dirph":"Choose…",
    "form.f.opt1":"SELARA | FACE — Face","form.f.opt2":"SELARA | BUST — Breast",
    "form.f.opt3":"SELARA | BODY — Body","form.f.opt4":"Combined programme",
    "form.f.opt5":"Not decided yet",
    "form.consent":"I consent to the processing of my personal data for the purpose of arranging a consultation.",
    "form.submit":"Book →","form.sending":"Sending…",
    "form.ok":"Request received! We will contact you within 2 hours.",
    "form.err.fields":"Please fill in your name and phone number.",
    "form.err.consent":"Please accept the data processing consent.",
  }
}

let lang = localStorage.getItem('selara-lang') || 'ru'

function setLang(l) {
  lang = l
  localStorage.setItem('selara-lang', l)
  document.documentElement.lang = l
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.toggle('active', b.textContent === l.toUpperCase()))
  applyLang()
}

function applyLang() {
  const t = T[lang]
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const v = t[el.dataset.i18n]
    if (v !== undefined) el.innerHTML = v
  })
  document.querySelectorAll('[data-i18n-ph]').forEach(el => {
    const v = t[el.dataset.i18nPh]
    if (v !== undefined) el.placeholder = v
  })
}

/* ── Shared init ── */
document.addEventListener('DOMContentLoaded', () => {
  /* dropdown — click toggle */
  document.querySelectorAll('.nav-drop-trigger').forEach(trigger => {
    const drop = trigger.closest('.nav-drop')
    trigger.addEventListener('click', e => {
      e.stopPropagation()
      const isOpen = drop.classList.contains('open')
      document.querySelectorAll('.nav-drop').forEach(d => d.classList.remove('open'))
      if (!isOpen) drop.classList.add('open')
    })
  })
  document.addEventListener('click', () =>
    document.querySelectorAll('.nav-drop').forEach(d => d.classList.remove('open'))
  )

  /* scroll reveal */
  const obs = new IntersectionObserver(entries =>
    entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('on') }),
    { threshold: .1 }
  )
  document.querySelectorAll('[data-r],[data-rl],[data-rr]').forEach(el => obs.observe(el))

  /* header scroll */
  const hdr = document.getElementById('hdr')
  if (hdr) window.addEventListener('scroll', () => hdr.classList.toggle('scrolled', scrollY > 40), { passive: true })

  /* FAQ */
  document.querySelectorAll('.faq-q').forEach(q => {
    q.addEventListener('click', () => q.closest('.faq-item').classList.toggle('open'))
  })

  /* form */
  const form = document.getElementById('leadForm')
  if (form) form.onsubmit = function(e) {
    e.preventDefault()
    const st = document.getElementById('formStatus')
    const t = T[lang]
    const data = new FormData(this)
    if (!data.get('name') || !data.get('phone')) { st.textContent = t['form.err.fields']; return }
    if (!data.get('consent')) { st.textContent = t['form.err.consent']; return }
    st.textContent = t['form.sending']
    setTimeout(() => { st.textContent = t['form.ok']; this.reset() }, 1200)
  }

  /* before/after slider */
  const vis = document.getElementById('baVis')
  if (vis) {
    const layer = document.getElementById('baLayer')
    const handle = document.getElementById('baHandle')
    let dragging = false
    const setPos = x => {
      const r = vis.getBoundingClientRect()
      const pct = Math.min(100, Math.max(0, (x - r.left) / r.width * 100))
      layer.style.clipPath = `inset(0 ${100-pct}% 0 0)`
      handle.style.left = pct + '%'
    }
    handle.addEventListener('mousedown', e => { dragging = true; e.preventDefault() })
    document.addEventListener('mousemove', e => { if (dragging) setPos(e.clientX) })
    document.addEventListener('mouseup', () => dragging = false)
    handle.addEventListener('touchstart', () => dragging = true, { passive: true })
    document.addEventListener('touchmove', e => { if (dragging) setPos(e.touches[0].clientX) }, { passive: true })
    document.addEventListener('touchend', () => dragging = false)
    setPos(vis.getBoundingClientRect().left + vis.offsetWidth * .5)
  }

  /* reviews carousel */
  const track = document.getElementById('revTrack')
  if (track) {
    document.getElementById('revPrev')?.addEventListener('click', () => track.scrollBy({ left: -380, behavior: 'smooth' }))
    document.getElementById('revNext')?.addEventListener('click', () => track.scrollBy({ left: 380, behavior: 'smooth' }))
  }

  /* init lang */
  setLang(lang)
})
