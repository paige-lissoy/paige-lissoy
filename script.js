// Nav background after scrolling
const nav = document.querySelector('.nav');
addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 40), { passive: true });

// Before / after sliders
document.querySelectorAll('.ba').forEach(fig => {
  const r = fig.querySelector('input');
  r.addEventListener('input', () => fig.style.setProperty('--pos', r.value + '%'));
});

// Service cards: play the clip while hovered or on screen (phones)
const hover = window.matchMedia('(hover:hover)').matches;
document.querySelectorAll('video.hoverplay').forEach(v => {
  if (hover) {
    const card = v.closest('article');
    card.addEventListener('mouseenter', () => v.play());
    card.addEventListener('mouseleave', () => v.pause());
  } else {
    new IntersectionObserver(([e]) => e.isIntersecting ? v.play() : v.pause(), { threshold: .6 }).observe(v);
  }
});

// Soft reveal on scroll
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .15 });
document.querySelectorAll('section > *, .grid article, blockquote, .ba').forEach(el => { el.classList.add('reveal'); io.observe(el); });

document.getElementById('y').textContent = new Date().getFullYear();
