const progress = document.getElementById("progress");
window.addEventListener("scroll", () => {
  const max = document.documentElement.scrollHeight - window.innerHeight;
  progress.style.width = `${max > 0 ? (window.scrollY / max) * 100 : 0}%`;
}, { passive: true });
document.getElementById("year").textContent = new Date().getFullYear();

// Smoothly reveal sections as they enter the viewport.
const revealTargets = document.querySelectorAll(
  ".intro, .building-copy, .tower, .property-card, .rent-copy, .story-section, .inquiry-section, .contact-heading, .contact-form"
);
revealTargets.forEach(el => el.classList.add("reveal"));
const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add("visible");
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });
revealTargets.forEach(el => observer.observe(el));
