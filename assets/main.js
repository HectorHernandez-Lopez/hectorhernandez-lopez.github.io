"use strict";
const filters = document.querySelector(".filters");
const cards = Array.from(document.querySelectorAll(".project[data-category]"));
const count = document.querySelector(".count");
if (filters && count && cards.length) {
  filters.hidden = false;
  filters.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-filter]");
    if (!button) return;
    const selected = button.dataset.filter;
    filters.querySelectorAll("button").forEach(item => item.setAttribute("aria-pressed", String(item === button)));
    let visible = 0;
    cards.forEach(card => {
      card.hidden = selected !== "all" && card.dataset.category !== selected;
      if (!card.hidden) visible += 1;
    });
    count.textContent = selected === "all" ? `Showing all ${visible} projects` : `Showing ${visible} projects: ${button.textContent}`;
  });
}
