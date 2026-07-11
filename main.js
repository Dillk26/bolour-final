/* Bolour Law — shared interactions */
(function(){
  // Formspree endpoint — replace YOUR_FORM_ID after creating account (see SEO-TODO.md)
  var FORM_ENDPOINT = 'https://formspree.io/f/mnjeadjq';

  // Header shrink on scroll
  var header = document.getElementById('header');
  if(header){
    var scrollThreshold = 48;
    function updateHeader(){
      header.classList.toggle('is-scrolled', window.scrollY > scrollThreshold);
    }
    updateHeader();
    window.addEventListener('scroll', updateHeader, {passive:true});
  }

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.querySelector('.mobile-menu');
  function closeMenu(){
    if(!toggle || !menu) return;
    toggle.classList.remove('open');
    menu.classList.remove('open');
    document.body.style.overflow = '';
  }
  if(toggle && menu){
    toggle.addEventListener('click', function(){
      toggle.classList.toggle('open');
      menu.classList.toggle('open');
      document.body.style.overflow = menu.classList.contains('open') ? 'hidden' : '';
    });
    menu.querySelectorAll('a').forEach(function(a){
      a.addEventListener('click', closeMenu);
    });
    document.addEventListener('keydown', function(e){
      if(e.key === 'Escape' && menu.classList.contains('open')) closeMenu();
    });
    window.addEventListener('resize', function(){
      if(window.innerWidth > 1000 && menu.classList.contains('open')) closeMenu();
    });
  }

  // Scroll reveals
  var reveals = document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); }
      });
    },{threshold:0.12, rootMargin:'0px 0px -40px 0px'});
    reveals.forEach(function(el){ io.observe(el); });
  } else {
    reveals.forEach(function(el){ el.classList.add('in'); });
  }

  // Practice areas carousel — transform-based infinite loop
  var carousel = document.querySelector('[data-carousel]');
  if(carousel){
    var viewport = carousel.querySelector('.pa-carousel-viewport');
    var track = carousel.querySelector('.pa-carousel-track');
    var dots = carousel.querySelectorAll('.pa-carousel-dots button');
    var prev = carousel.querySelector('[data-carousel-prev]');
    var next = carousel.querySelector('[data-carousel-next]');
    var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var realSlides = Array.from(track.querySelectorAll('.pa-slide'));
    var count = realSlides.length;
    var autoplayTimer = null;
    var autoplayPaused = false;

    var headClone = realSlides[count - 1].cloneNode(true);
    var tailClone = realSlides[0].cloneNode(true);
    [headClone, tailClone].forEach(function(clone){
      clone.classList.add('pa-slide--clone');
      clone.setAttribute('aria-hidden', 'true');
    });
    track.insertBefore(headClone, realSlides[0]);
    track.appendChild(tailClone);

    var slides = track.querySelectorAll('.pa-slide');
    var index = 1;
    var lastCloneIndex = count + 1;

    function logical(i){
      if(i <= 0) return count - 1;
      if(i >= lastCloneIndex) return 0;
      return i - 1;
    }

    function updateDots(logical){
      dots.forEach(function(dot, j){
        dot.classList.toggle('is-active', j === logical);
        dot.setAttribute('aria-selected', j === logical ? 'true' : 'false');
      });
    }

    function apply(animate){
      track.classList.toggle('is-snapping', !animate || reducedMotion);
      track.style.transform = 'translate3d(' + (-slides[index].offsetLeft) + 'px,0,0)';
      updateDots(logical(index));
    }

    function snapIfClone(){
      if(index === lastCloneIndex){
        index = 1;
        apply(false);
        return true;
      }
      if(index === 0){
        index = count;
        apply(false);
        return true;
      }
      return false;
    }

    function moveBy(delta, fromUser){
      index += delta;
      apply(true);
      if(reducedMotion && snapIfClone()){ /* instant loop */ }
      if(fromUser) resetAutoplay();
    }

    function goToLogical(i, fromUser){
      index = ((i % count) + count) % count + 1;
      apply(true);
      if(fromUser) resetAutoplay();
    }

    function startAutoplay(){
      if(reducedMotion || autoplayPaused) return;
      stopAutoplay();
      autoplayTimer = setInterval(function(){ moveBy(1, false); }, 5000);
    }

    function stopAutoplay(){
      if(autoplayTimer){ clearInterval(autoplayTimer); autoplayTimer = null; }
    }

    function resetAutoplay(){
      stopAutoplay();
      startAutoplay();
    }

    track.addEventListener('transitionend', function(e){
      if(e.target !== track || e.propertyName !== 'transform') return;
      snapIfClone();
    });

    dots.forEach(function(dot, i){
      dot.addEventListener('click', function(){ goToLogical(i, true); });
    });
    if(prev) prev.addEventListener('click', function(){ moveBy(-1, true); });
    if(next) next.addEventListener('click', function(){ moveBy(1, true); });

    carousel.addEventListener('mouseenter', function(){ autoplayPaused = true; stopAutoplay(); });
    carousel.addEventListener('mouseleave', function(){ autoplayPaused = false; startAutoplay(); });
    carousel.addEventListener('focusin', function(){ autoplayPaused = true; stopAutoplay(); });
    carousel.addEventListener('focusout', function(e){
      if(!carousel.contains(e.relatedTarget)){
        autoplayPaused = false;
        startAutoplay();
      }
    });
    document.addEventListener('visibilitychange', function(){
      if(document.hidden) stopAutoplay();
      else startAutoplay();
    });

    track.addEventListener('keydown', function(e){
      if(e.key === 'ArrowRight'){ e.preventDefault(); moveBy(1, true); }
      if(e.key === 'ArrowLeft'){ e.preventDefault(); moveBy(-1, true); }
    });

    window.addEventListener('resize', function(){ apply(false); });

    apply(false);
    startAutoplay();
  }

  // Practice areas page — line-art draw on scroll
  var lineArts = document.querySelectorAll('.lineart');
  if(lineArts.length && 'IntersectionObserver' in window){
    var lineIo = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(e.isIntersecting){ e.target.classList.add('draw'); lineIo.unobserve(e.target); }
      });
    },{threshold:0.25});
    lineArts.forEach(function(el){ lineIo.observe(el); });
  } else if(lineArts.length) {
    lineArts.forEach(function(el){ el.classList.add('draw'); });
  }

  // Contact form — Formspree
  var form = document.getElementById('contactForm');
  if(form){
    var success = document.getElementById('formSuccess');
    var error = document.getElementById('formError');
    var submitBtn = form.querySelector('[type="submit"]');

    form.addEventListener('submit', function(e){
      e.preventDefault();
      var ok = true;
      form.querySelectorAll('[required]').forEach(function(f){
        if(!f.value.trim()){ f.style.borderColor = '#b3503f'; ok = false; }
        else { f.style.borderColor = ''; }
      });
      if(!ok) return;

      if(FORM_ENDPOINT.indexOf('YOUR_FORM_ID') !== -1){
        if(error){
          error.textContent = 'Form is not yet connected. Please call (310) 853-8558 or email rebecca@bolourlaw.com.';
          error.classList.add('show');
        }
        return;
      }

      if(submitBtn){ submitBtn.disabled = true; submitBtn.textContent = 'Sending…'; }
      if(error) error.classList.remove('show');
      if(success) success.classList.remove('show');

      var data = new FormData(form);
      var fn = form.querySelector('#fn');
      var ln = form.querySelector('#ln');
      var em = form.querySelector('#em');
      if(fn && ln && fn.value.trim() && ln.value.trim()){
        data.set('name', fn.value.trim() + ' ' + ln.value.trim());
      }
      if(em && em.value.trim()){
        data.set('_replyto', em.value.trim());
      }
      fetch(FORM_ENDPOINT, {
        method: 'POST',
        body: data,
        headers: { 'Accept': 'application/json' }
      }).then(function(res){
        if(res.ok){
          if(success){ success.classList.add('show'); success.scrollIntoView({behavior:'smooth',block:'center'}); }
          form.reset();
        } else {
          return res.json().then(function(body){
            throw new Error(body.error || 'Submission failed');
          });
        }
      }).catch(function(err){
        if(error){
          error.textContent = err && err.message
            ? err.message
            : 'Something went wrong. Please call (310) 853-8558 or email rebecca@bolourlaw.com.';
          error.classList.add('show');
        }
      }).finally(function(){
        if(submitBtn){
          submitBtn.disabled = false;
          submitBtn.innerHTML = 'Send Message <span class="arr">→</span>';
        }
      });
    });
  }
})();
