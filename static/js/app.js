/* Turakurgan Mechanical Plant — Vanilla ES6 Interactions (Zero jQuery) */
(function () {
  'use strict';

  /* 1. Sticky Header Scroll Shadow */
  const header = document.getElementById('site-header');
  if (header) {
    const onScroll = () => {
      header.classList.toggle('is-scrolled', window.scrollY > 12);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* 2. Mobile Navigation Drawer */
  const mobileBtn = document.getElementById('mobile-menu-toggle');
  const mobileDrawer = document.getElementById('mobile-drawer');
  if (mobileBtn && mobileDrawer) {
    mobileBtn.addEventListener('click', () => {
      const open = mobileDrawer.classList.toggle('is-open');
      mobileBtn.setAttribute('aria-expanded', String(open));
    });
  }

  /* 3. Hero Slider */
  const hero = document.getElementById('hero-slider');
  if (hero) {
    const slides = Array.from(hero.querySelectorAll('.hero__slide'));
    const dots = Array.from(hero.querySelectorAll('.hero__dot'));
    const prevBtn = hero.querySelector('[data-hero-prev]');
    const nextBtn = hero.querySelector('[data-hero-next]');
    let idx = 0;
    let timer = null;

    const showSlide = (nextIdx) => {
      idx = (nextIdx + slides.length) % slides.length;
      slides.forEach((s, i) => s.classList.toggle('is-active', i === idx));
      dots.forEach((d, i) => d.classList.toggle('is-active', i === idx));
    };

    const startAuto = () => {
      if (slides.length < 2) return;
      stopAuto();
      timer = window.setInterval(() => showSlide(idx + 1), 6500);
    };

    const stopAuto = () => {
      if (timer) window.clearInterval(timer);
    };

    if (prevBtn) prevBtn.addEventListener('click', () => { showSlide(idx - 1); startAuto(); });
    if (nextBtn) nextBtn.addEventListener('click', () => { showSlide(idx + 1); startAuto(); });
    dots.forEach((dot, i) => dot.addEventListener('click', () => { showSlide(i); startAuto(); }));

    hero.addEventListener('mouseenter', stopAuto);
    hero.addEventListener('mouseleave', startAuto);
    startAuto();
  }

  /* 4. Animated Metrics Counters */
  const counters = document.querySelectorAll('[data-counter]');
  if (counters.length && 'IntersectionObserver' in window) {
    const animateCounter = (el) => {
      const target = parseInt(el.getAttribute('data-counter'), 10);
      if (Number.isNaN(target)) return;
      const suffix = el.getAttribute('data-suffix') || '';
      const duration = 1100;
      const start = performance.now();

      const step = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.round(eased * target) + suffix;
        if (progress < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.3 }
    );
    counters.forEach((el) => observer.observe(el));
  }

  /* 5. Quick Quote Modal */
  const quoteModal = document.getElementById('quote-modal');
  const quoteSubject = document.getElementById('modal-quote-subject');
  const quoteProductId = document.getElementById('modal-quote-product-id');
  const quoteSubtitle = document.getElementById('modal-quote-part-label');

  const closeQuoteModal = () => {
    if (!quoteModal) return;
    quoteModal.classList.remove('is-open');
    document.body.style.overflow = '';
  };

  document.querySelectorAll('[data-open-quote]').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (!quoteModal) return;
      const partName = btn.getAttribute('data-part-name') || '';
      const partGost = btn.getAttribute('data-part-gost') || '';
      const partId = btn.getAttribute('data-part-id') || '';

      if (quoteSubject) {
        quoteSubject.value = partGost ? `${partName} (${partGost})` : partName;
      }
      if (quoteProductId) quoteProductId.value = partId;
      if (quoteSubtitle) {
        quoteSubtitle.textContent = partName
          ? `${partName}${partGost ? ' · ' + partGost : ''}`
          : '';
        quoteSubtitle.style.display = partName ? 'block' : 'none';
      }

      const statusBox = quoteModal.querySelector('.form-status');
      if (statusBox) {
        statusBox.className = 'form-status';
        statusBox.textContent = '';
      }

      quoteModal.classList.add('is-open');
      document.body.style.overflow = 'hidden';
    });
  });

  if (quoteModal) {
    quoteModal.querySelectorAll('[data-close-modal]').forEach((el) => {
      el.addEventListener('click', closeQuoteModal);
    });
    quoteModal.addEventListener('click', (e) => {
      if (e.target === quoteModal) closeQuoteModal();
    });
  }

  /* 6. Gallery & Product Lightbox */
  const lightbox = document.getElementById('lightbox');
  if (lightbox) {
    const lbImg = document.getElementById('lightbox-img');
    const lbCaption = document.getElementById('lightbox-caption');
    const triggers = Array.from(document.querySelectorAll('[data-lightbox-src]'));
    let lbIndex = 0;

    const showLb = (index) => {
      if (!triggers.length) return;
      lbIndex = (index + triggers.length) % triggers.length;
      const el = triggers[lbIndex];
      lbImg.src = el.getAttribute('data-lightbox-src');
      lbImg.alt = el.getAttribute('data-lightbox-caption') || '';
      lbCaption.textContent = el.getAttribute('data-lightbox-caption') || '';
      lightbox.classList.add('is-open');
      document.body.style.overflow = 'hidden';
      const showNav = triggers.length > 1;
      lightbox.querySelectorAll('[data-lb-prev], [data-lb-next]').forEach((b) => {
        b.style.display = showNav ? 'inline-flex' : 'none';
      });
    };

    const closeLb = () => {
      lightbox.classList.remove('is-open');
      document.body.style.overflow = '';
    };

    triggers.forEach((el, i) => el.addEventListener('click', () => showLb(i)));
    lightbox.querySelector('[data-lb-close]')?.addEventListener('click', closeLb);
    lightbox.querySelector('[data-lb-prev]')?.addEventListener('click', () => showLb(lbIndex - 1));
    lightbox.querySelector('[data-lb-next]')?.addEventListener('click', () => showLb(lbIndex + 1));
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox) closeLb();
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        closeLb();
        closeQuoteModal();
      } else if (lightbox.classList.contains('is-open')) {
        if (e.key === 'ArrowLeft') showLb(lbIndex - 1);
        if (e.key === 'ArrowRight') showLb(lbIndex + 1);
      }
    });
  } else {
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeQuoteModal();
    });
  }

  /* 7. AJAX Contact & Quote Forms */
  document.querySelectorAll('[data-ajax-inquiry]').forEach((form) => {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const statusBox = form.querySelector('.form-status');
      const submitBtn = form.querySelector('button[type="submit"]');
      const defaultLabel = submitBtn ? submitBtn.textContent : '';
      const sendingLabel = submitBtn?.getAttribute('data-sending') || 'Sending...';

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = sendingLabel;
      }

      try {
        const res = await fetch(form.action, {
          method: 'POST',
          headers: { 'X-Requested-With': 'XMLHttpRequest' },
          body: new FormData(form),
        });
        const data = await res.json();
        if (statusBox) {
          statusBox.textContent = data.message || '';
          statusBox.className = 'form-status ' + (res.ok && data.ok ? 'is-success' : 'is-error');
        }
        if (res.ok && data.ok) {
          form.reset();
        }
      } catch (err) {
        if (statusBox) {
          statusBox.textContent = 'Network error. Please try again.';
          statusBox.className = 'form-status is-error';
        }
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = defaultLabel;
        }
      }
    });
  });
})();
