document.getElementById('year').textContent = new Date().getFullYear();

const lines = [
  '$ git push origin main',
  '→ validation des entrées ............ OK',
  '→ réservation de l’IP 192.168.35.51 .. OK',
  '→ terraform apply (conteneur LXC) .... OK',
  '→ installation de Nginx + clonage .... OK',
  '✔ application en ligne (HTTP 200)'
];
const term = document.getElementById('term');
let l = 0, c = 0;
(function type() {
  if (l >= lines.length) return;
  if (c <= lines[l].length) {
    term.textContent = lines.slice(0, l).join('\n') + (l ? '\n' : '') + lines[l].slice(0, c++);
    setTimeout(type, 22);
  } else { l++; c = 0; setTimeout(type, 260); }
})();

const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')), { threshold: .15 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
