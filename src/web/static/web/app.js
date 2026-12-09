// Prognose's one optional script (AD-11). Every page works without it.

// Safari restores a page from its back/forward cache even when the server said
// no-store, so Back after «Logg ut» would show the company's page again. A
// restored page asks the server instead, which sends a visitor without a login
// to the login page (AD-6, NFR-10). The flag below tells the list's own scroll-save
// (further down) that a reload is already in flight, so it does not save a scroll
// position the browser itself may have already reset.
let suppressScrollSaveForReload = false;
window.addEventListener("pageshow", (event) => {
  if (event.persisted) {
    suppressScrollSaveForReload = true;
    window.location.reload();
  }
});

// The confirmation of a saved settings change (FR-21, UX-DR37, NFR-11). A status message that
// is already in the page when it loads is often not read, and after the unusual-weeks switch has
// reloaded the page focus would sit on the page itself. So the script makes the message
// focusable by script only (tabindex -1, not a tab stop) and moves focus to it: it is read, and
// Tab goes on from it (WCAG 2.2 SC 2.4.3 and 4.1.3). The server shows the message once, so a
// reload or Back finds none and nothing moves. Without the script the message is in the page
// as before and nothing moves.
const confirmation = document.querySelector(".confirmation");
if (confirmation) {
  confirmation.setAttribute("tabindex", "-1");
  confirmation.focus();
}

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

// The hint «Rull sidelengs for å se eldre uker.» (NFR-6, UX): the sentence is in the page
// hidden, so a browser without the script never shows it. The script shows it only while the
// frame can really scroll (its content is wider than the frame) and ties it to the frame with
// aria-describedby only then, because a hidden sentence that a reader's software still
// read out would say something untrue about a chart that fits. The check is made again when
// the page has loaded and when the window changes size, since the frame's width changes with it.
const chartHint = chartFrames.length > 0 ? document.querySelector("[data-chart-hint]") : null;
const updateChartHint = () => {
  if (chartHint === null) {
    return;
  }
  const scrolls = Array.from(chartFrames).some((frame) => frame.scrollWidth > frame.clientWidth);
  chartHint.hidden = !scrolls;
  chartFrames.forEach((frame) => {
    if (scrolls) {
      frame.setAttribute("aria-describedby", chartHint.id);
    } else {
      frame.removeAttribute("aria-describedby");
    }
  });
};
updateChartHint();
window.addEventListener("load", updateChartHint);
window.addEventListener("resize", updateChartHint);

// The product list (UX-DR19, UX-DR36). Everything here is an enhancement: without the
// script the search form, Tab and Enter do all of it.
const productList = document.querySelector("[data-product-list]");
const searchField = document.querySelector("[data-product-search]");
const searchStatus = productList && productList.querySelector("[data-search-status]");
const productLinks = () => Array.from(productList.querySelectorAll("a.pcard, a.prow"));
// A product's number is the last part of its address and its name is the title of its card or row.
const numberOf = (link) => link.getAttribute("href").split("/").filter(Boolean).pop();
const nameOf = (link) => link.querySelector(".nm").textContent;

// What the search says goes into a status region that is always in the page, never hidden,
// so that a screen reader announces it (WCAG 2.2 SC 4.1.3): the message and the link for no
// match when nothing matches, and how many products match when something does. The
// wording is the server's: one template holds the sentence and the link, and another holds the
// sentence for one match and the pattern for several, with a token for the number. This copies
// them in or empties the region, and writes only when what is said changes, so a reader is not
// told the same thing twice.
const noMatchTemplate = productList && productList.querySelector("template[data-no-match]");
const matchTemplate = productList && productList.querySelector("template[data-match-count]");
const COUNT_TOKEN = "{count}";
// What the region says now: "" when empty, "none" for no match, otherwise the number of matches.
const statusNow = () => {
  const first = searchStatus.firstElementChild;
  if (first === null) {
    return "";
  }
  const count = first.getAttribute("data-count");
  return count === null ? "none" : count;
};
const showMatchCount = (count) => {
  const fragment = matchTemplate.content.cloneNode(true);
  const sentence = fragment.firstElementChild;
  const pattern = count === 1 ? matchTemplate.dataset.singular : matchTemplate.dataset.plural;
  sentence.textContent = pattern.replace(COUNT_TOKEN, String(count));
  sentence.setAttribute("data-count", String(count));
  searchStatus.replaceChildren(fragment);
};
const showSearchStatus = (searching, shown) => {
  let wanted = "";
  if (searching) {
    wanted = shown === 0 ? "none" : String(shown);
  }
  if (wanted === statusNow()) {
    return;
  }
  if (wanted === "") {
    searchStatus.replaceChildren();
  } else if (wanted === "none") {
    searchStatus.replaceChildren(noMatchTemplate.content.cloneNode(true));
  } else {
    showMatchCount(shown);
  }
};

// Filtering while typing follows the idea of the server (web/search.py): the number or the
// name contains the text, without regard to case. The page holds every product of the
// company, and the server hides the ones that do not match a search, so this can both narrow
// and broaden the list. A group with no product left is hidden, and so is nothing else: the
// message for no match, or the count of matches, goes in the status region.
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
  showSearchStatus(needle !== "", shown);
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
// found where the last one was. The position is saved on the overview itself, both when a
// product is clicked there and when the page is left by any other way («Start med …», a
// middle click, a typed address). The product screen must never save it — not by clicking a
// product link in its own sidebar, and not on leaving (Back, its own previous and next links,
// closing the tab) — because its own sidebar is a separate copy of the list, and saving from
// it would overwrite the overview's value with whatever that copy's scroll happens to be at
// that moment. `#valgt-produkt` (the product screen's own `<main>`, rendered unconditionally by
// product.html, regardless of sales history) tells the two pages apart.
// Storage can be missing or refuse, and then nothing is kept.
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

if (productList && searchField && searchStatus && noMatchTemplate && matchTemplate) {
  searchField.addEventListener("input", filterProducts);
  productList.addEventListener("keydown", moveBetweenProducts);
  productList.addEventListener("click", (event) => {
    if (event.target.closest("a.pcard, a.prow") && !document.querySelector("#valgt-produkt")) {
      rememberScroll();
    }
  });
  if (!document.querySelector("#valgt-produkt")) {
    window.addEventListener("pagehide", () => {
      if (!suppressScrollSaveForReload) {
        rememberScroll();
      }
    });
  }
  filterProducts();
  restoreScroll();
}

// Innstillinger (AD-11, D-4). Without this script the field that the saved method does not
// use is disabled, so a change of method and its setting takes two saves. With it, choosing
// the other method enables the setting that method uses and disables the other at once,
// before saving, so both go in one POST. A disabled field is not sent and keeps its saved
// value on the server. The note «Ikke i bruk …» and its place in the field's description
// follow the field. Enabling and disabling a field is silent to a screen reader, so when the
// reader changes the method, a status region that is empty when the page loads says which two
// fields the method switches: the label of each with the hint or the note that the page
// already holds for it (NFR-11, WCAG 2.2 SC 4.1.3). The script has no wording of its own.
const settingsForm = document.querySelector("[data-settings-form]");
if (settingsForm) {
  const methodChoices = Array.from(settingsForm.querySelectorAll("[data-method-choice]"));
  const methodFields = Array.from(settingsForm.querySelectorAll("[data-used-by]"));
  const methodStatus = settingsForm.querySelector("[data-method-status]");
  const sentenceOf = (field) => {
    const label = field.querySelector("label");
    const used = !field.querySelector("input").disabled;
    const detail = field.querySelector(used ? ".field-hint:not(.field-unused)" : ".field-unused");
    if (!label || !detail) {
      return null;
    }
    return `${label.textContent}: ${detail.textContent}`.replace(/\.$/, "");
  };
  const announceMethod = () => {
    if (!methodStatus) {
      return;
    }
    const sentences = methodFields.map(sentenceOf).filter(Boolean);
    methodStatus.textContent = sentences.length > 0 ? `${sentences.join(". ")}.` : "";
  };
  const applyMethod = () => {
    const chosen = methodChoices.find((choice) => choice.checked);
    if (!chosen) {
      return;
    }
    methodFields.forEach((field) => {
      const input = field.querySelector("input");
      if (!input) {
        return;
      }
      const note = field.querySelector(".field-unused");
      const used = field.dataset.usedBy === chosen.value;
      input.disabled = !used;
      const tokens = (input.dataset.describedby || "").split(" ").filter(Boolean);
      if (note) {
        note.hidden = used;
        if (!used) {
          tokens.push(note.id);
        }
      }
      input.setAttribute("aria-describedby", tokens.join(" "));
    });
  };
  methodChoices.forEach((choice) =>
    choice.addEventListener("change", () => {
      applyMethod();
      announceMethod();
    }),
  );
  // A browser that restores the form's state when the page is shown again may check another
  // choice than the page was rendered with, so the fields follow the choice again.
  window.addEventListener("pageshow", applyMethod);
  applyMethod();
}

// The unusual-weeks switch below the chart (AD-11, D-5, UX-DR25). Without this script the
// small button «Lagre» next to the switch sends the change. With it, the button is hidden and
// the form is sent when the switch is toggled by mouse, touch or Space. The form sends the
// state the box is in, not «change», so a second submit sets the same state (NFR-10).
const unusualSwitch = document.querySelector("[data-unusual-switch]");
if (unusualSwitch) {
  const switchBox = unusualSwitch.querySelector("[data-switch-box]");
  const switchSave = unusualSwitch.querySelector("[data-switch-save]");
  if (switchBox && switchSave) {
    switchSave.hidden = true;
    switchBox.addEventListener("change", () => {
      if (typeof unusualSwitch.requestSubmit === "function") {
        unusualSwitch.requestSubmit();
      } else {
        unusualSwitch.submit();
      }
    });
  }
}
