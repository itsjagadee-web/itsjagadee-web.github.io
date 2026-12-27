// Minimal zero-dependency enhancements for Jagadee's GitHub Pages portfolio.
(function () {
  const toggle = document.querySelector(".nav-toggle");
  const links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", () => {
      const open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    links.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        links.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Fetch public repo count from GitHub's public REST API (no auth, graceful fallback).
  const repoEl = document.getElementById("stat-repos");
  if (repoEl) {
    fetch("https://api.github.com/users/itsjagadee-web")
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && typeof data.public_repos === "number") {
          repoEl.textContent = String(data.public_repos);
        }
      })
      .catch(() => {
        // Leave fallback dash quietly on offline/rate-limit.
      });
  }
})();
