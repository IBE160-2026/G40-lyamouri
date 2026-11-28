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
// frame out later. A reader who has touched the chart itself is left where they are; a
// scroll of the page does not count, because it says nothing about the chart. Without the
// script the frame opens at the oldest weeks, and the summary and the table give the forecast.
const chartFrames = document.querySelectorAll("[data-chart-frame]");
const touchedFrames = new Set();
chartFrames.forEach((frame) => {
  ["pointerdown", "touchstart", "wheel", "keydown"].forEach((name) => {
    frame.addEventListener(
      name,
      () => {
        touchedFrames.add(frame);
      },
      { once: true, passive: true },
    );
  });
});
const showNewestWeeks = () => {
  chartFrames.forEach((frame) => {
    if (!touchedFrames.has(frame)) {
      frame.scrollLeft = frame.scrollWidth;
    }
  });
};
showNewestWeeks();
window.addEventListener("load", showNewestWeeks);

// The product list (UX-DR19, UX-DR36). Everything here is an enhancement: without the
// script the search form, Tab and Enter do all of it.
const productList = document.querySelector("[data-product-list]");
const searchField = document.querySelector("[data-product-search]");
const productLinks = () => Array.from(productList.querySelectorAll("a.pcard, a.prow"));
// A product's number is the last part of its address and its name is the title of its card or row.
const numberOf = (link) => link.getAttribute("href").split("/").filter(Boolean).pop();
const nameOf = (link) => link.querySelector(".nm").textContent;

// Filtering while typing follows the rule of the server (web/search.py): the number or the
// name contains the text, without regard to case. A group with no product left is hidden,
// and so is the list when nothing matches, where the message and its link show instead.
const filterProducts = () => {
  const needle = searchField.value.trim().toLowerCase();
  productLinks().forEach((link) => {
    const found =
      needle === "" ||
      numberOf(link).toLowerCase().includes(needle) ||
      nameOf(link).toLowerCase().includes(needle);
    link.hidden = !found;
  });
  let shown = 0;
  productList.querySelectorAll(".group").forEach((group) => {
    const visible = group.querySelectorAll("a.pcard:not([hidden]), a.prow:not([hidden])").length;
    group.hidden = visible === 0;
    shown += visible;
  });
  const noMatch = productList.querySelector(".no-match");
  if (noMatch) {
    noMatch.hidden = needle === "" || shown > 0;
  }
};

// ↑ and ↓ move between the visible products, from the search field and from a product,
// and Enter opens the product in focus as a link does. Other keys, and keys with a
// modifier, are left alone.
const moveBetweenProducts = (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
    return;
  }
  const step = { ArrowDown: 1, ArrowUp: -1 }[event.key];
  if (step === undefined) {
    return;
  }
  const links = productLinks().filter((link) => !link.hidden);
  const index = links.indexOf(document.activeElement);
  let target = null;
  if (document.activeElement === searchField) {
    target = step === 1 ? links[0] : null;
  } else if (index !== -1) {
    target = index + step < 0 ? searchField : links[index + step];
  }
  if (target) {
    event.preventDefault();
    target.focus();
  }
};

// The list keeps its scroll position when a product is selected, so the next product is
// found where the last one was. Storage can be missing or refuse, and then nothing is kept.
const SCROLL_KEY = "prognose.list-scroll";
const rememberScroll = () => {
  try {
    sessionStorage.setItem(SCROLL_KEY, String(productList.scrollTop));
  } catch {
    // No storage: the list opens at the top.
  }
};
const restoreScroll = () => {
  try {
    const saved = Number(sessionStorage.getItem(SCROLL_KEY));
    if (Number.isFinite(saved) && saved > 0) {
      productList.scrollTop = saved;
    }
  } catch {
    // No storage: the list opens at the top.
  }
};

if (productList && searchField) {
  searchField.addEventListener("input", filterProducts);
  productList.addEventListener("keydown", moveBetweenProducts);
  productList.addEventListener("click", (event) => {
    if (event.target.closest("a.pcard, a.prow")) {
      rememberScroll();
    }
  });
  filterProducts();
  restoreScroll();
}
