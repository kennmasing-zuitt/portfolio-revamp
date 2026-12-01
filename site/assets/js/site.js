/* Native dialog provides focus containment, Escape and background inertness. */
const menu = document.querySelector("#mobile-menu");
const toggle = document.querySelector("#menu-toggle");
const close = document.querySelector("#menu-close");
function closeMenu() {
  menu.close();
}
toggle.addEventListener("click", () => {
  menu.showModal();
  toggle.setAttribute("aria-expanded", "true");
  document.body.classList.add("menu-open");
  close.focus();
});
close.addEventListener("click", closeMenu);
menu.addEventListener("keydown", (event) => {
  if (event.key !== "Tab") return;
  const focusable = [...menu.querySelectorAll("a[href], button")];
  const first = focusable[0];
  const last = focusable[focusable.length - 1];
  if (event.shiftKey && document.activeElement === first) {
    event.preventDefault();
    last.focus();
  } else if (!event.shiftKey && document.activeElement === last) {
    event.preventDefault();
    first.focus();
  }
});
menu.addEventListener("close", () => {
  toggle.setAttribute("aria-expanded", "false");
  document.body.classList.remove("menu-open");
  toggle.focus({ preventScroll: true });
});
menu
  .querySelectorAll("a")
  .forEach((link) => link.addEventListener("click", closeMenu));
window.matchMedia("(min-width: 1024px)").addEventListener("change", (event) => {
  if (event.matches && menu.open) closeMenu();
});

const links = [...document.querySelectorAll(".rail nav a")];
const sections = links.map((link) =>
  document.querySelector(link.getAttribute("href")),
);
const railAction = document.querySelector(".rail .primary");
const footerAction = document.querySelector(".footer .primary");
function updateSection() {
  // The rail stops above Contact, but its button can otherwise remain visible
  // briefly alongside Email me while the footer enters a tall viewport.
  const footerButton = footerAction.getBoundingClientRect();
  const footerVisible =
    footerButton.top < innerHeight && footerButton.bottom > 0;
  railAction.style.visibility = footerVisible ? "hidden" : "";
  railAction.tabIndex = footerVisible ? -1 : 0;
  const line = window.innerHeight * 0.35;
  let active = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= line) active = section;
  }
  links.forEach((link) => {
    if (link.hash === `#${active.id}`)
      link.setAttribute("aria-current", "true");
    else link.removeAttribute("aria-current");
  });
}
const sectionObserver = new IntersectionObserver(updateSection, {
  rootMargin: "-10% 0px -55% 0px",
  threshold: [0, 1],
});
sections.forEach((section) => sectionObserver.observe(section));
window.addEventListener("scroll", updateSection, { passive: true });
updateSection();

// Removing video sources makes the poster the actual reduced-motion fallback,
// rather than pausing on a frame that may already have started to play.
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const videos = [...document.querySelectorAll("video")];
function updateMotion() {
  videos.forEach((video) => {
    const source = video.querySelector("source");
    if (reducedMotion.matches) {
      video.pause();
      video.removeAttribute("autoplay");
      if (source.hasAttribute("src")) {
        source.dataset.src = source.getAttribute("src");
        source.removeAttribute("src");
        video.load();
      }
    } else if (source.dataset.src) {
      source.src = source.dataset.src;
      video.setAttribute("autoplay", "");
      video.load();
      video.play().catch(() => {
        /* Poster remains if autoplay is blocked. */
      });
    }
  });
}
reducedMotion.addEventListener("change", updateMotion);
updateMotion();
