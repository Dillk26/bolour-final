/* Practice Areas preview — interactive demos */
(function(){
  var areas = [
    { id:'divorce', num:'01', title:'Dissolution of Marriage', desc:'Guiding you through every phase of divorce with clarity, strategy, and protection of your interests.' },
    { id:'support', num:'02', title:'Spousal & Child Support', desc:'Establishing fair, accurate support orders grounded in a careful review of finances.' },
    { id:'property', num:'03', title:'Property Division', desc:'Navigating the division of complex assets and community property with precision.' },
    { id:'custody', num:'04', title:'Child Custody', desc:'Advocating for parenting arrangements that protect your children and your bond with them.' },
    { id:'modifications', num:'05', title:'Support & Custody Modifications', desc:'Post-judgment changes to support and custody as your circumstances evolve.' },
    { id:'partnerships', num:'06', title:'Domestic Partnerships', desc:'Representation in the formation and dissolution of domestic partnerships.' },
    { id:'parentage', num:'07', title:'Parentage', desc:'Establishing legal parentage and the rights and responsibilities that follow.' },
    { id:'dvro', num:'08', title:'Domestic Violence Restraining Orders', desc:'Acting swiftly to protect your safety and the safety of those you love.' }
  ];

  /* B: Split panel */
  var split = document.querySelector('[data-demo="split"]');
  if(split){
    var nav = split.querySelector('.pa-split-nav');
    var detail = split.querySelector('.pa-split-detail');
    areas.forEach(function(a, i){
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pa-split-btn' + (i === 0 ? ' is-active' : '');
      btn.dataset.id = a.id;
      btn.innerHTML = '<span class="row"><span class="num">' + a.num + '</span><h3>' + a.title + '</h3></span>';
      btn.addEventListener('click', function(){
        split.querySelectorAll('.pa-split-btn').forEach(function(b){ b.classList.remove('is-active'); });
        btn.classList.add('is-active');
        detail.querySelector('.num-lg').textContent = a.num;
        detail.querySelector('h3').textContent = a.title;
        detail.querySelector('p').textContent = a.desc;
        detail.querySelector('a').href = 'practice-areas.html#' + a.id;
      });
      nav.appendChild(btn);
    });
    detail.querySelector('a').href = 'practice-areas.html#divorce';
  }

  /* C: Pathways */
  var pathMap = {
    separation: ['divorce','property','support','partnerships'],
    children: ['custody','parentage','modifications'],
    financial: ['support','property','modifications'],
    safety: ['dvro']
  };
  function applyPath(key){
    var allowed = pathMap[key] || [];
    document.querySelectorAll('[data-path-item]').forEach(function(link){
      if(allowed.indexOf(link.dataset.pathItem) >= 0) link.classList.remove('is-hidden');
      else link.classList.add('is-hidden');
    });
    var note = document.querySelector('[data-path-note]');
    if(note){
      var labels = { separation:'separation & divorce', children:'children & parenting', financial:'financial matters', safety:'urgent protection' };
      note.textContent = 'Showing ' + labels[key] + ' · ';
    }
  }
  document.querySelectorAll('[data-path]').forEach(function(card){
    card.addEventListener('click', function(){
      var key = card.dataset.path;
      document.querySelectorAll('[data-path]').forEach(function(c){ c.classList.remove('is-active'); });
      card.classList.add('is-active');
      applyPath(key);
    });
  });
  var activePath = document.querySelector('[data-path].is-active');
  if(activePath) applyPath(activePath.dataset.path);

  /* E: Tabs */
  document.querySelectorAll('[data-tab-group]').forEach(function(group){
    var tabs = group.querySelectorAll('[data-tab]');
    var panels = group.querySelectorAll('[data-tab-panel]');
    tabs.forEach(function(tab){
      tab.addEventListener('click', function(){
        var id = tab.dataset.tab;
        tabs.forEach(function(t){ t.classList.remove('is-active'); });
        panels.forEach(function(p){ p.classList.remove('is-active'); });
        tab.classList.add('is-active');
        group.querySelector('[data-tab-panel="' + id + '"]').classList.add('is-active');
      });
    });
  });

  /* F: Accordion */
  document.querySelectorAll('[data-accordion]').forEach(function(acc){
    acc.querySelectorAll('.pa-acc-trigger').forEach(function(trigger){
      trigger.addEventListener('click', function(){
        var item = trigger.closest('.pa-acc-item');
        var wasOpen = item.classList.contains('is-open');
        acc.querySelectorAll('.pa-acc-item').forEach(function(i){ i.classList.remove('is-open'); });
        if(!wasOpen) item.classList.add('is-open');
      });
    });
  });

  /* G: Carousel */
  var carousel = document.querySelector('[data-carousel]');
  if(carousel){
    var track = carousel.querySelector('.pa-carousel-track');
    var dotsWrap = carousel.querySelector('.pa-carousel-dots');
    areas.forEach(function(a, i){
      var slide = document.createElement('article');
      slide.className = 'pa-slide';
      slide.innerHTML = '<span class="num">' + a.num + '</span><h3>' + a.title + '</h3><p>' + a.desc + '</p><a class="btn btn-ghost" href="practice-areas.html#' + a.id + '">Learn more <span class="arr">→</span></a>';
      track.appendChild(slide);
      var dot = document.createElement('button');
      dot.type = 'button';
      dot.setAttribute('aria-label', 'Go to slide ' + (i + 1));
      if(i === 0) dot.classList.add('is-active');
      dot.addEventListener('click', function(){
        slide.scrollIntoView({ behavior:'smooth', inline:'start', block:'nearest' });
      });
      dotsWrap.appendChild(dot);
    });
    var slides = track.querySelectorAll('.pa-slide');
    var dots = dotsWrap.querySelectorAll('button');
    var prev = carousel.querySelector('[data-carousel-prev]');
    var next = carousel.querySelector('[data-carousel-next]');
    var idx = 0;
    function goTo(i){
      idx = (i + slides.length) % slides.length;
      slides[idx].scrollIntoView({ behavior:'smooth', inline:'start', block:'nearest' });
      dots.forEach(function(d, j){ d.classList.toggle('is-active', j === idx); });
    }
    prev.addEventListener('click', function(){ goTo(idx - 1); });
    next.addEventListener('click', function(){ goTo(idx + 1); });
    track.addEventListener('scroll', function(){
      var left = track.scrollLeft;
      var best = 0, bestDist = Infinity;
      slides.forEach(function(s, i){
        var d = Math.abs(s.offsetLeft - left);
        if(d < bestDist){ bestDist = d; best = i; }
      });
      idx = best;
      dots.forEach(function(d, j){ d.classList.toggle('is-active', j === idx); });
    }, { passive:true });
  }

  /* Preview nav highlight on scroll */
  var sections = document.querySelectorAll('.preview-block[id]');
  var links = document.querySelectorAll('.preview-nav a');
  if(sections.length && links.length && 'IntersectionObserver' in window){
    var obs = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(e.isIntersecting){
          links.forEach(function(a){
            a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id);
          });
        }
      });
    }, { rootMargin:'-40% 0px -50% 0px', threshold:0 });
    sections.forEach(function(s){ obs.observe(s); });
  }
})();
