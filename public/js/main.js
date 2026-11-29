(() => {
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".site-nav");
  const groups = Array.from(document.querySelectorAll(".nav-group"));

  const closeGroups = (except = null) => {
    groups.forEach((group) => {
      if (group === except) return;
      group.classList.remove("is-open");
      const button = group.querySelector("button");
      if (button) button.setAttribute("aria-expanded", "false");
    });
  };

  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      if (!open) closeGroups();
    });
  }

  groups.forEach((group) => {
    const button = group.querySelector("button");
    if (!button) return;
    button.addEventListener("click", (event) => {
      event.stopPropagation();
      const willOpen = !group.classList.contains("is-open");
      closeGroups(group);
      group.classList.toggle("is-open", willOpen);
      button.setAttribute("aria-expanded", String(willOpen));
    });
  });

  document.addEventListener("click", () => closeGroups());
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeGroups();
  });

  const toc = document.querySelector(".doc-toc");
  const doc = document.querySelector("article.doc");
  if (!toc || !doc) return;

  const headings = Array.from(doc.querySelectorAll("h2[id]"));
  const links = Array.from(toc.querySelectorAll('a[href^="#"]'));
  if (!headings.length || !links.length) return;

  const syncActive = () => {
    let current = headings[0];
    headings.forEach((heading) => {
      if (heading.getBoundingClientRect().top <= 120) current = heading;
    });
    links.forEach((link) => {
      link.classList.toggle("is-active", link.getAttribute("href") === `#${current.id}`);
    });
  };

  syncActive();
  window.addEventListener("scroll", syncActive, { passive: true });
})();
