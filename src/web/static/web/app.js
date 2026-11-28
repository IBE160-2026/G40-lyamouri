// Prognose's one optional script (AD-11). Every page works without it.

// Safari restores a page from its back/forward cache even when the server said
// no-store, so Back after «Logg ut» would show the company's page again. A
// restored page asks the server instead, which sends a visitor without a login
// to the login page (AD-6, NFR-10).
window.addEventListener("pageshow", (event) => {
  if (event.persisted) {
    window.location.reload();
  }
});

// A long chart is wider than its panel and scrolls inside its own frame. It opens at the
// right edge, so the newest weeks and the forecast show first (AD-11). The scroll is made
// when the script runs and again when the page has loaded, because a browser may lay the
// frame out later; a reader who has already touched the page is left where they are.
// Without the script the frame opens at the oldest weeks, and the summary and the table
// give the forecast.
const chartFrames = document.querySelectorAll("[data-chart-frame]");
let pageTouched = false;
["pointerdown", "touchstart", "wheel", "keydown"].forEach((name) => {
  window.addEventListener(
    name,
    () => {
      pageTouched = true;
    },
    { once: true, passive: true },
  );
});
const showNewestWeeks = () => {
  if (pageTouched) {
    return;
  }
  chartFrames.forEach((frame) => {
    frame.scrollLeft = frame.scrollWidth;
  });
};
showNewestWeeks();
window.addEventListener("load", showNewestWeeks);
