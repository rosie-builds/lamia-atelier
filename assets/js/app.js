/* LAMIA ATELIER — site behaviour (vanilla, no build step) */
(function () {
  "use strict";

  var DATA = window.LAMIA_DATA || { products: [], categories: [] };
  var B = window.LAMIA_BASE || "";
  var P = {};
  DATA.products.forEach(function (p) { P[p.slug] = p; });

  var LS = {
    get: function (k, d) {
      try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; }
    },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  function lang() { return document.documentElement.getAttribute("data-lang") || "en"; }
  function isAr() { return lang() === "ar"; }
  function pick(en, ar) { return isAr() ? ar : en; }
  function money(n) { return "$" + Number(n).toLocaleString("en-US"); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]; }); }
  function ref(prefix) {
    var s = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789", out = "";
    for (var i = 0; i < 6; i++) out += s[Math.floor(Math.random() * s.length)];
    return prefix + "-" + out;
  }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------------- theme ---------------- */
  function setTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    try { localStorage.setItem("lamia-theme", t); } catch (e) {}
  }
  var themeBtn = $("#themeBtn");
  if (themeBtn) themeBtn.addEventListener("click", function () {
    setTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
  });

  /* ---------------- language ---------------- */
  function applyLang(l) {
    document.documentElement.setAttribute("data-lang", l);
    document.documentElement.setAttribute("lang", l === "ar" ? "ar" : "en");
    document.documentElement.setAttribute("dir", l === "ar" ? "rtl" : "ltr");
    try { localStorage.setItem("lamia-lang", l); } catch (e) {}
    $$("[data-ph-en]").forEach(function (el) {
      el.setAttribute("placeholder", l === "ar" ? el.getAttribute("data-ph-ar") : el.getAttribute("data-ph-en"));
    });
    $$("[data-alt-en]").forEach(function (el) {
      el.setAttribute("alt", l === "ar" ? el.getAttribute("data-alt-ar") : el.getAttribute("data-alt-en"));
    });
    $$("option[data-en]").forEach(function (el) {
      el.textContent = l === "ar" ? el.getAttribute("data-ar") : el.getAttribute("data-en");
    });
    renderCart();
    renderWishlistPage();
    if (window.__lamiaAfterLang) window.__lamiaAfterLang();
  }
  var langBtn = $("#langBtn");
  if (langBtn) langBtn.addEventListener("click", function () {
    applyLang(isAr() ? "en" : "ar");
  });
  applyLang(lang());

  /* ---------------- header nav ---------------- */
  var menuBtn = $("#menuBtn"), navPanel = $("#navPanel");
  if (menuBtn && navPanel) {
    menuBtn.addEventListener("click", function () {
      var open = navPanel.hasAttribute("hidden");
      if (open) { navPanel.removeAttribute("hidden"); } else { navPanel.setAttribute("hidden", ""); }
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
    navPanel.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { navPanel.setAttribute("hidden", ""); document.body.style.overflow = ""; menuBtn.setAttribute("aria-expanded", "false"); }
    });
  }
  var drop = $(".nav-drop");
  if (drop) {
    var dropBtn = $(".nav-drop-btn", drop);
    dropBtn.addEventListener("click", function () {
      var open = drop.classList.toggle("is-open");
      dropBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("click", function (e) {
      if (!drop.contains(e.target)) { drop.classList.remove("is-open"); dropBtn.setAttribute("aria-expanded", "false"); }
    });
  }

  /* ---------------- reveal on scroll ---------------- */
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }) : null;
  $$(".reveal").forEach(function (el) { if (io) io.observe(el); else el.classList.add("in"); });
  if (location.search.indexOf("shot") > -1) { $$(".reveal").forEach(function (el) { el.classList.add("in"); }); }
  setTimeout(function () { $$(".reveal").forEach(function (el) { if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add("in"); }); }, 400);

  /* ---------------- rails ---------------- */
  $$("[data-rail]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var rail = document.getElementById(btn.getAttribute("data-rail"));
      if (!rail) return;
      var card = rail.querySelector(".card");
      var w = card ? card.getBoundingClientRect().width + 20 : 300;
      var dir = Number(btn.getAttribute("data-dir"));
      rail.scrollBy({ left: dir * w * (isAr() ? -2 : 2), behavior: "smooth" });
    });
  });

  /* ---------------- cart ---------------- */
  function cart() { return LS.get("lamia-cart", []); }
  function saveCart(c) { LS.set("lamia-cart", c); renderCart(); }

  function addToCart(slug, size, qty) {
    var c = cart();
    var line = c.filter(function (l) { return l.slug === slug && l.size === size; })[0];
    if (line) { line.qty += qty || 1; }
    else { c.push({ slug: slug, size: size || "M", qty: qty || 1 }); }
    saveCart(c);
    toast(pick("Added to your bag", "أُضيف إلى حقيبتك"));
  }
  function cartCount() { return cart().reduce(function (n, l) { return n + l.qty; }, 0); }
  function cartTotal() {
    return cart().reduce(function (n, l) { var p = P[l.slug]; return n + (p ? p.price * l.qty : 0); }, 0);
  }

  function lineHTML(l, i) {
    var p = P[l.slug];
    if (!p) return "";
    var name = pick(p.name, p.nameAr);
    var meta = pick(p.colour + " · " + p.fabric, p.fabricAr + " · " + p.colourAr);
    return '<div class="cart-line">' +
      '<a href="' + B + '/product/' + p.slug + '.html"><img src="' + p.img + '" alt="' + esc(name) + '"></a>' +
      '<div><h4>' + esc(name) + '</h4><p class="cl-meta">' + esc(meta) + ' · ' + esc(l.size) + '</p>' +
      '<div class="qty"><button data-qty="-1" data-i="' + i + '" aria-label="minus">−</button><span>' + l.qty + '</span><button data-qty="1" data-i="' + i + '" aria-label="plus">+</button></div></div>' +
      '<div class="cl-right"><span class="cl-price">' + money(p.price * l.qty) + '</span>' +
      '<button class="cl-remove" data-remove="' + i + '">' + pick("Remove", "إزالة") + '</button></div></div>';
  }

  function renderCart() {
    var c = cart();
    var count = cartCount();
    $$(".cart-count").forEach(function (el) { el.textContent = count; el.setAttribute("data-count", count); });
    var box = $("#cartLines");
    if (box) {
      box.innerHTML = c.length ? c.map(lineHTML).join("") :
        '<p class="st-empty">' + pick("Your bag is empty.", "حقيبتك فارغة.") + '</p>';
    }
    var sub = $("#cartSubtotal");
    if (sub) sub.textContent = money(cartTotal());
    var pageLines = $("#cartPageLines");
    if (pageLines) {
      pageLines.innerHTML = c.length ? c.map(lineHTML).join("") :
        '<p class="st-empty">' + pick("Your bag is empty.", "حقيبتك فارغة.") + ' <a class="link-mini" href="/shop">' + pick("Shop the collection", "تسوقي المجموعة") + '</a></p>';
    }
    var ps = $("#pageSubtotal");
    if (ps) ps.textContent = money(cartTotal());
    renderCheckoutSummary();
  }

  document.addEventListener("click", function (e) {
    var q = e.target.closest("[data-qty]");
    if (q) {
      var c = cart(), i = Number(q.getAttribute("data-i"));
      c[i].qty += Number(q.getAttribute("data-qty"));
      if (c[i].qty < 1) c.splice(i, 1);
      saveCart(c); return;
    }
    var r = e.target.closest("[data-remove]");
    if (r) { var c2 = cart(); c2.splice(Number(r.getAttribute("data-remove")), 1); saveCart(c2); return; }
  });

  var cartBtn = $("#cartBtn"), drawer = $("#cartDrawer");
  function openDrawer() { if (!drawer) return; drawer.removeAttribute("hidden"); drawer.setAttribute("aria-hidden", "false"); document.body.style.overflow = "hidden"; }
  function closeDrawer() { if (!drawer) return; drawer.setAttribute("hidden", ""); drawer.setAttribute("aria-hidden", "true"); document.body.style.overflow = ""; }
  if (cartBtn) cartBtn.addEventListener("click", openDrawer);
  $$("[data-close-drawer]").forEach(function (b) { b.addEventListener("click", closeDrawer); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { closeDrawer(); closeSearch(); } });

  /* ---------------- wishlist ---------------- */
  function wish() { return LS.get("lamia-wish", []); }
  function toggleWish(slug) {
    var w = wish(), i = w.indexOf(slug);
    if (i > -1) { w.splice(i, 1); toast(pick("Removed from wishlist", "أُزيل من قائمة الأمنيات")); }
    else { w.push(slug); toast(pick("Saved to wishlist", "حُفظ في قائمة الأمنيات")); }
    LS.set("lamia-wish", w);
    syncWish();
  }
  function syncWish() {
    var w = wish();
    $$("[data-wish]").forEach(function (b) {
      var on = w.indexOf(b.getAttribute("data-wish")) > -1;
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    $$(".wish-count").forEach(function (el) { el.textContent = w.length; el.setAttribute("data-count", w.length); });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-wish]");
    if (b) { e.preventDefault(); toggleWish(b.getAttribute("data-wish")); }
  });

  function renderWishlistPage() {
    var grid = $("#wishGrid");
    if (!grid) return;
    var w = wish();
    grid.innerHTML = w.map(function (slug) {
      var p = P[slug];
      if (!p) return "";
      return '<article class="card"><a class="card-media" href="' + B + '/product/' + p.slug + '.html">' +
        '<img src="' + p.img + '" alt="' + esc(pick(p.name, p.nameAr)) + '"></a>' +
        '<button class="wish-btn" data-wish="' + p.slug + '" aria-pressed="true" aria-label="' + pick("Remove", "إزالة") + '">' +
        '<svg viewBox="0 0 20 20"><path d="M10 16.5S3.5 12.4 3.5 7.9A3.4 3.4 0 0110 5.6a3.4 3.4 0 016.5 2.3c0 4.5-6.5 8.6-6.5 8.6z"/></svg></button>' +
        '<div class="card-info"><h3><a href="' + B + '/product/' + p.slug + '.html">' + esc(pick(p.name, p.nameAr)) + '</a></h3>' +
        '<p class="card-meta">' + esc(pick(p.colour + " " + p.fabric.toLowerCase(), p.fabricAr + " " + p.colourAr)) + '</p>' +
        '<p class="card-price">' + money(p.price) + '</p></div></article>';
    }).join("");
    var empty = $("#wishEmpty");
    if (empty) { if (w.length) empty.setAttribute("hidden", ""); else empty.removeAttribute("hidden"); }
  }

  /* ---------------- toast ---------------- */
  var toastEl = $("#toast"), toastTimer;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.removeAttribute("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.setAttribute("hidden", ""); }, 2600);
  }

  /* ---------------- search ---------------- */
  var overlay = $("#searchOverlay"), input = $("#searchInput"), results = $("#searchResults");
  function openSearch() {
    if (!overlay) return;
    overlay.removeAttribute("hidden");
    document.body.style.overflow = "hidden";
    setTimeout(function () { if (input) input.focus(); }, 60);
    renderSearch("");
  }
  function closeSearch() {
    if (!overlay) return;
    overlay.setAttribute("hidden", "");
    document.body.style.overflow = "";
  }
  var searchBtn = $("#searchBtn");
  if (searchBtn) searchBtn.addEventListener("click", openSearch);
  var searchClose = $("#searchClose");
  if (searchClose) searchClose.addEventListener("click", closeSearch);
  if (overlay) overlay.addEventListener("click", function (e) { if (e.target === overlay) closeSearch(); });

  function renderSearch(q) {
    if (!results) return;
    q = (q || "").trim().toLowerCase();
    var list = DATA.products.filter(function (p) {
      if (!q) return p.price > 700;
      return (p.name + " " + p.nameAr + " " + p.colour + " " + p.colourAr + " " + p.fabric + " " + p.fabricAr + " " + p.cat).toLowerCase().indexOf(q) > -1;
    }).slice(0, 8);
    results.innerHTML = list.map(function (p) {
      return '<a class="sr-card" href="' + B + '/product/' + p.slug + '.html"><img src="' + p.img + '" alt=""><h4>' +
        esc(pick(p.name, p.nameAr)) + '</h4><p>' + money(p.price) + '</p></a>';
    }).join("") || '<p class="st-empty">' + pick("No match. Try “satin”, “bridal”, “olive”.", "لا نتيجة. جرّبي «ساتان» أو «زفاف» أو «زيتي».") + '</p>';
  }
  if (input) input.addEventListener("input", function () { renderSearch(input.value); });

  /* ---------------- shop filters ---------------- */
  var grid = $("#shopGrid");
  if (grid) {
    var state = { cat: "all", colour: "all", length: "all", q: "", sort: "featured", newOnly: false };
    var cards = $$(".card", grid);
    var params = new URLSearchParams(location.search);
    if (params.get("cat")) state.cat = params.get("cat");
    if (params.get("filter") === "new") state.newOnly = true;
    var isCollection = grid.hasAttribute("data-coll");

    function applyFilters() {
      var shown = 0;
      cards.forEach(function (card) {
        var okCat = state.cat === "all" || card.getAttribute("data-cat") === state.cat;
        var okCol = state.colour === "all" || card.getAttribute("data-colour") === state.colour;
        var okLen = state.length === "all" || card.getAttribute("data-length") === state.length;
        var okQ = !state.q || card.getAttribute("data-name").indexOf(state.q) > -1;
        var okNew = !state.newOnly || card.getAttribute("data-badge") !== "";
        var ok = okCat && okCol && okLen && okQ && okNew;
        card.style.display = ok ? "" : "none";
        if (ok) shown++;
      });
      var cnt = $("#shopCount");
      if (cnt) cnt.textContent = shown + (isAr() ? " قطعة" : shown === 1 ? " piece" : " pieces");
      var empty = $("#shopEmpty");
      if (empty) { if (shown) empty.setAttribute("hidden", ""); else empty.removeAttribute("hidden"); }
      var clear = $("#clearFilters");
      if (clear) {
        var any = state.cat !== "all" || state.colour !== "all" || state.length !== "all" || state.q || state.newOnly;
        if (any) clear.removeAttribute("hidden"); else clear.setAttribute("hidden", "");
      }
      sortCards();
    }
    function sortCards() {
      var arr = cards.slice();
      if (state.sort === "price-asc") arr.sort(function (a, b) { return +a.getAttribute("data-price") - +b.getAttribute("data-price"); });
      else if (state.sort === "price-desc") arr.sort(function (a, b) { return +b.getAttribute("data-price") - +a.getAttribute("data-price"); });
      else if (state.sort === "name") arr.sort(function (a, b) { return a.getAttribute("data-name").localeCompare(b.getAttribute("data-name")); });
      else arr.sort(function (a, b) { return (+a.getAttribute("data-index") || 0) - (+b.getAttribute("data-index") || 0); });
      arr.forEach(function (c) { grid.appendChild(c); });
    }
    cards.forEach(function (c, i) { c.setAttribute("data-index", i); });

    $$(".chip[data-filter='cat']").forEach(function (chip) {
      if (chip.getAttribute("data-value") === state.cat) {
        $$(".chip[data-filter='cat']").forEach(function (c) { c.classList.remove("is-on"); });
        chip.classList.add("is-on");
      }
      chip.addEventListener("click", function () {
        var v = chip.getAttribute("data-value");
        if (isCollection && v !== grid.getAttribute("data-coll")) {
          location.href = B + "/shop.html?cat=" + v; return;
        }
        $$(".chip[data-filter='cat']").forEach(function (c) { c.classList.remove("is-on"); });
        chip.classList.add("is-on");
        state.cat = v; applyFilters();
      });
    });
    $$(".sw").forEach(function (s) {
      s.addEventListener("click", function () {
        var v = s.getAttribute("data-value");
        var on = s.classList.contains("is-on");
        $$(".sw").forEach(function (x) { x.classList.remove("is-on"); });
        if (!on) { s.classList.add("is-on"); state.colour = v; } else { state.colour = "all"; }
        applyFilters();
      });
    });
    var lenSel = $("#lengthSel");
    if (lenSel) lenSel.addEventListener("change", function () { state.length = lenSel.value; applyFilters(); });
    var sortSel = $("#sortSel");
    if (sortSel) sortSel.addEventListener("change", function () { state.sort = sortSel.value; applyFilters(); });
    var shopSearch = $("#shopSearch");
    if (shopSearch) shopSearch.addEventListener("input", function () { state.q = shopSearch.value.trim().toLowerCase(); applyFilters(); });
    var clearBtn = $("#clearFilters");
    if (clearBtn) clearBtn.addEventListener("click", function () {
      state = { cat: "all", colour: "all", length: "all", q: "", sort: "featured", newOnly: false };
      if (shopSearch) shopSearch.value = "";
      if (lenSel) lenSel.value = "all";
      if (sortSel) sortSel.value = "featured";
      $$(".sw").forEach(function (x) { x.classList.remove("is-on"); });
      $$(".chip[data-filter='cat']").forEach(function (c, i) { c.classList.toggle("is-on", i === 0); });
      applyFilters();
    });
    applyFilters();
  }

  /* ---------------- PDP ---------------- */
  var pdp = $(".pdp");
  if (pdp) {
    var mainImg = $("#pdpMain");
    $$(".pdp-thumb").forEach(function (t) {
      t.addEventListener("click", function () {
        $$(".pdp-thumb").forEach(function (x) { x.classList.remove("is-on"); });
        t.classList.add("is-on");
        if (mainImg) { mainImg.style.opacity = 0; setTimeout(function () { mainImg.src = t.getAttribute("data-src"); mainImg.style.opacity = 1; }, 120); }
      });
    });
    var chosenSize = null;
    $$(".size").forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".size").forEach(function (x) { x.classList.remove("is-on"); });
        b.classList.add("is-on");
        chosenSize = b.getAttribute("data-size");
        var note = $("#sizeNote");
        if (note) {
          note.textContent = chosenSize === "MTM"
            ? pick("Made to measure: we will email a measurement sheet after the order.", "حسب المقاس: سنرسل ورقة مقاسات بالبريد بعد الطلب.")
            : pick("Fitted in the atelier or made to your measurements, no extra charge.", "يُضبط في الأتيليه أو يُصنع على مقاسك دون مقابل.");
        }
      });
    });
    var add = $("#addToBag");
    if (add) add.addEventListener("click", function () {
      if (!chosenSize) {
        toast(pick("Choose a size first", "اختاري المقاس أولًا"));
        var s = $(".sizes"); if (s) s.scrollIntoView({ block: "center", behavior: "smooth" });
        return;
      }
      addToCart(pdp.getAttribute("data-slug"), chosenSize, 1);
      openDrawer();
    });
  }

  /* ---------------- checkout ---------------- */
  function renderCheckoutSummary() {
    var sum = $("#checkoutSummary");
    if (!sum) return;
    var c = cart(), total = cartTotal();
    var rows = c.map(function (l) {
      var p = P[l.slug]; if (!p) return "";
      return '<div class="sum-row"><span>' + esc(pick(p.name, p.nameAr)) + ' · ' + esc(l.size) + ' × ' + l.qty + '</span><span>' + money(p.price * l.qty) + '</span></div>';
    }).join("");
    var ship = total > 400 || total === 0 ? pick("Complimentary", "مجاني") : money(25);
    sum.innerHTML = '<h2>' + pick("Order summary", "ملخص الطلب") + '</h2>' + (rows || '<p class="st-empty">' + pick("Your bag is empty.", "حقيبتك فارغة.") + '</p>') +
      '<div class="sum-row"><span>' + pick("Subtotal", "الإجمالي") + '</span><span>' + money(total) + '</span></div>' +
      '<div class="sum-row"><span>' + pick("Shipping", "الشحن") + '</span><span>' + ship + '</span></div>' +
      '<div class="sum-row"><strong>' + pick("Total", "المجموع") + '</strong><strong>' + money(total + (total > 400 || total === 0 ? 0 : 25)) + '</strong></div>' +
      '<p class="drawer-note">' + pick("Demonstration checkout. No payment is taken.", "دفع تجريبي. لا يُخصم أي مبلغ.") + '</p>';
  }

  var checkoutForm = $("#checkoutForm");
  if (checkoutForm) checkoutForm.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!checkoutForm.checkValidity()) { checkoutForm.reportValidity(); return; }
    var c = cart();
    if (!c.length) { toast(pick("Your bag is empty.", "حقيبتك فارغة.")); return; }
    var fd = new FormData(checkoutForm);
    var order = {
      ref: ref("LAM"), date: new Date().toISOString(),
      name: fd.get("name"), email: fd.get("email"), city: fd.get("city"), country: fd.get("country"),
      pay: fd.get("pay"),
      lines: c.map(function (l) { var p = P[l.slug]; return { name: pick(p.name, p.nameAr), size: l.size, qty: l.qty, price: p.price, img: p.img }; }),
      total: cartTotal() + (cartTotal() > 400 ? 0 : 25)
    };
    var orders = LS.get("lamia-orders", []);
    orders.unshift(order);
    LS.set("lamia-orders", orders);
    LS.set("lamia-cart", []);
    renderCart();
    var box = $("#orderConfirm");
    if (box) {
      box.innerHTML = '<p class="eyebrow">' + pick("Order placed", "تم الطلب") + '</p>' +
        '<h2>' + pick("Thank you, " + esc(order.name), "شكرًا يا " + esc(order.name)) + '</h2>' +
        '<p class="order-ref">' + order.ref + '</p>' +
        '<p>' + pick("Your pieces go into cutting this week. We will email " + esc(order.email) + " when the first fitting is ready.", "قطعك تدخل القص هذا الأسبوع. سنراسل " + esc(order.email) + " حين يصبح القياس الأول جاهزًا.") + '</p>' +
        '<p class="drawer-note">' + pick("Demonstration only: no order was sent and no payment was taken.", "للعرض فقط: لم يُرسل طلب ولم يُخصم مبلغ.") + '</p>' +
        '<p style="margin-top:22px"><a class="btn btn-solid" href="/orders">' + pick("See my orders", "طلباتي") + '</a></p>';
      box.removeAttribute("hidden");
      box.scrollIntoView({ behavior: "smooth", block: "center" });
      checkoutForm.style.display = "none";
    }
  });

  /* ---------------- orders page ---------------- */
  function renderOrders() {
    var list = $("#ordersList");
    if (!list) return;
    var orders = LS.get("lamia-orders", []);
    if (!orders.length) {
      list.innerHTML = '<p class="st-empty">' + pick("No orders yet on this device.", "لا طلبات بعد على هذا الجهاز.") + ' <a class="link-mini" href="/shop">' + pick("Start with the collection", "ابدئي بالمجموعة") + '</a></p>';
      return;
    }
    list.innerHTML = orders.map(function (o) {
      var lines = o.lines.map(function (l) { return '<span>' + esc(l.name) + ' · ' + esc(l.size) + ' × ' + l.qty + ' — ' + money(l.price * l.qty) + '</span>'; }).join("");
      var d = new Date(o.date);
      return '<article class="order-card"><header><div><h3>' + o.ref + '</h3>' +
        '<p class="card-meta">' + d.toLocaleDateString(isAr() ? "ar-EG-u-nu-latn" : "en-GB", { day: "numeric", month: "long", year: "numeric" }) + ' · ' + esc(o.city || "") + '</p></div>' +
        '<strong>' + money(o.total) + '</strong></header>' +
        '<div class="order-lines">' + lines + '</div>' +
        '<p class="drawer-note">' + pick("Status: in cutting. Demonstration order, nothing was charged.", "الحالة: في القص. طلب تجريبي، لم يُخصم شيء.") + '</p></article>';
    }).join("");
  }

  /* ---------------- forms ---------------- */
  var apptForm = $("#apptForm");
  if (apptForm) apptForm.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!apptForm.checkValidity()) { apptForm.reportValidity(); return; }
    var fd = new FormData(apptForm);
    var appt = {
      ref: ref("APT"), name: fd.get("name"), email: fd.get("email"), phone: fd.get("phone"),
      type: fd.get("type"), date: fd.get("date"), time: fd.get("time"), notes: fd.get("notes"),
      created: new Date().toISOString()
    };
    var all = LS.get("lamia-appts", []); all.unshift(appt); LS.set("lamia-appts", all);
    var box = $("#apptResult");
    if (box) {
      box.innerHTML = '<p class="eyebrow">' + pick("Requested", "تم الطلب") + '</p>' +
        '<h3 style="margin:6px 0 10px">' + pick("We will confirm by email", "سنؤكد بالبريد") + '</h3>' +
        '<p class="order-ref">' + appt.ref + '</p>' +
        '<p>' + esc(appt.date) + ' · ' + esc(appt.time) + '<br>' + esc(appt.type) + '</p>' +
        '<p class="drawer-note">' + pick("Demonstration only: nothing was sent.", "للعرض فقط: لم يُرسل شيء.") + '</p>';
      box.removeAttribute("hidden");
      apptForm.reset();
    }
  });

  var contactForm = $("#contactForm");
  if (contactForm) contactForm.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!contactForm.checkValidity()) { contactForm.reportValidity(); return; }
    var fd = new FormData(contactForm);
    var all = LS.get("lamia-enquiries", []);
    all.unshift({ ref: ref("MSG"), name: fd.get("name"), email: fd.get("email"), subject: fd.get("subject"), message: fd.get("message"), created: new Date().toISOString() });
    LS.set("lamia-enquiries", all);
    var box = $("#contactResult");
    if (box) {
      box.innerHTML = '<p class="eyebrow">' + pick("Sent", "أُرسل") + '</p><h3 style="margin:6px 0 10px">' +
        pick("Thank you — we reply within one working day.", "شكرًا — نجيب خلال يوم عمل واحد.") + '</h3>' +
        '<p class="drawer-note">' + pick("Demonstration only: the message was not sent anywhere.", "للعرض فقط: لم تُرسل الرسالة إلى أي مكان.") + '</p>';
      box.removeAttribute("hidden");
      contactForm.reset();
    }
  });

  var newsForm = $("#newsForm");
  if (newsForm) newsForm.addEventListener("submit", function (e) {
    e.preventDefault();
    var email = $("#newsEmail");
    if (!email || !email.value || email.value.indexOf("@") < 0) { if (email) email.focus(); return; }
    var note = $("#newsNote");
    if (note) { note.textContent = pick("You are on the list. Nothing is sent from this demo.", "أنت على القائمة. لا يُرسل شيء من هذا العرض."); note.removeAttribute("hidden"); }
    newsForm.reset();
  });

  /* ---------------- studio ---------------- */
  var gate = $("#studioGate"), app = $("#studioApp");
  if (gate && app) {
    var CODE = "studio-lamia";
    var qp = new URLSearchParams(location.search).get("code");
    if (qp === CODE) { sessionStorage.setItem("lamia-studio", "1"); }
    if (sessionStorage.getItem("lamia-studio") === "1") { gate.setAttribute("hidden", ""); app.removeAttribute("hidden"); initStudio(); }
    $("#studioForm").addEventListener("submit", function (e) {
      e.preventDefault();
      var v = $("#studioCode").value.trim();
      if (v === CODE) { sessionStorage.setItem("lamia-studio", "1"); gate.setAttribute("hidden", ""); app.removeAttribute("hidden"); initStudio(); }
      else { toast(pick("Wrong passcode", "كلمة المرور غير صحيحة")); }
    });
    var exit = $("#studioExit");
    if (exit) exit.addEventListener("click", function () { sessionStorage.removeItem("lamia-studio"); location.reload(); });
  }

  function initStudio() {
    var stock = LS.get("lamia-stock", {});
    var orders = LS.get("lamia-orders", []);
    var appts = LS.get("lamia-appts", []);
    var stats = $("#studioStats");
    if (stats) {
      stats.innerHTML =
        '<div class="stat"><b>' + DATA.products.length + '</b><span>' + pick("Pieces", "قطعة") + '</span></div>' +
        '<div class="stat"><b>' + orders.length + '</b><span>' + pick("Orders", "طلب") + '</span></div>' +
        '<div class="stat"><b>' + appts.length + '</b><span>' + pick("Appointments", "موعد") + '</span></div>' +
        '<div class="stat"><b>' + DATA.categories.length + '</b><span>' + pick("Occasions", "مناسبة") + '</span></div>';
    }
    var panel = $("#studioPanel");
    function productsTab() {
      var rows = DATA.products.map(function (p) {
        var on = stock[p.slug] !== false;
        return '<tr><td><div class="st-row-prod"><img src="' + p.img + '" alt=""><div><strong>' + esc(pick(p.name, p.nameAr)) + '</strong><br><span class="card-meta">' + esc(p.cat) + ' · ' + esc(pick(p.colour, p.colourAr)) + '</span></div></div></td>' +
          '<td>' + money(p.price) + '</td><td>' + esc(p.fabric) + '</td>' +
          '<td><span class="st-pill ' + (on ? "on" : "") + '">' + (on ? pick("In production", "في الإنتاج") : pick("Paused", "موقوف")) + '</span></td>' +
          '<td><button class="btn btn-ghost btn-sm" data-stock="' + p.slug + '">' + (on ? pick("Pause", "إيقاف") : pick("Resume", "تشغيل")) + '</button></td></tr>';
      }).join("");
      panel.innerHTML = '<div class="table-scroll"><table class="st-table"><thead><tr><th>' + pick("Piece", "القطعة") + '</th><th>' + pick("Price", "السعر") + '</th><th>' + pick("Fabric", "القماش") + '</th><th>' + pick("Status", "الحالة") + '</th><th></th></tr></thead><tbody>' + rows + '</tbody></table></div>';
    }
    function ordersTab() {
      if (!orders.length) { panel.innerHTML = '<p class="st-empty">' + pick("No orders on this device yet. Place one from the checkout to see it here.", "لا طلبات على هذا الجهاز بعد. نفّذي طلبًا من صفحة الدفع ليظهر هنا.") + '</p>'; return; }
      panel.innerHTML = '<div class="table-scroll"><table class="st-table"><thead><tr><th>' + pick("Reference", "المرجع") + '</th><th>' + pick("Client", "العميلة") + '</th><th>' + pick("Pieces", "القطع") + '</th><th>' + pick("Total", "المجموع") + '</th><th>' + pick("Status", "الحالة") + '</th></tr></thead><tbody>' +
        orders.map(function (o) {
          return '<tr><td><strong>' + o.ref + '</strong></td><td>' + esc(o.name) + '<br><span class="card-meta">' + esc(o.email) + '</span></td>' +
            '<td>' + o.lines.map(function (l) { return esc(l.name) + " × " + l.qty; }).join("<br>") + '</td>' +
            '<td>' + money(o.total) + '</td><td><span class="st-pill on">' + pick("In cutting", "في القص") + '</span></td></tr>';
        }).join("") + '</tbody></table></div>';
    }
    function apptsTab() {
      if (!appts.length) { panel.innerHTML = '<p class="st-empty">' + pick("No appointments booked on this device yet.", "لا مواعيد محجوزة على هذا الجهاز بعد.") + '</p>'; return; }
      panel.innerHTML = '<div class="table-scroll"><table class="st-table"><thead><tr><th>' + pick("Reference", "المرجع") + '</th><th>' + pick("Client", "العميلة") + '</th><th>' + pick("When", "الموعد") + '</th><th>' + pick("Type", "النوع") + '</th></tr></thead><tbody>' +
        appts.map(function (a) {
          return '<tr><td><strong>' + a.ref + '</strong></td><td>' + esc(a.name) + '<br><span class="card-meta">' + esc(a.phone || a.email) + '</span></td>' +
            '<td>' + esc(a.date) + ' · ' + esc(a.time) + '</td><td>' + esc(a.type) + '</td></tr>';
        }).join("") + '</tbody></table></div>';
    }
    $$(".studio-tab").forEach(function (t) {
      t.addEventListener("click", function () {
        $$(".studio-tab").forEach(function (x) { x.classList.remove("is-on"); });
        t.classList.add("is-on");
        var tab = t.getAttribute("data-tab");
        if (tab === "products") productsTab(); else if (tab === "orders") ordersTab(); else apptsTab();
      });
    });
    panel.addEventListener("click", function (e) {
      var b = e.target.closest("[data-stock]");
      if (!b) return;
      var slug = b.getAttribute("data-stock");
      stock[slug] = stock[slug] === false ? true : false;
      LS.set("lamia-stock", stock);
      productsTab();
    });
    productsTab();
  }

  /* ---------------- boot ---------------- */
  syncWish();
  renderCart();
  renderOrders();
  renderWishlistPage();
  window.__lamiaAfterLang = function () { renderOrders(); renderCheckoutSummary(); };
})();
