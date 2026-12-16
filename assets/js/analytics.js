/* Mixpanel events for the published site.

   tools/build_pages.py adds this file to every page it deploys, after a line
   that sets window.MP = {token, page, lang}. Pages without that line (the
   local copies under _alt/, _local/ and the Webflow mirrors) never load it.

   On localhost nothing is sent: each event is logged to the console and kept
   in window.__mpEvents, so the tracking can be checked without touching the
   production project.

   Every event carries page, lang and automated (see below).

   Events
     Page Viewed            page, lang
     Section Viewed         page, section            once per section per visit
     Case Study Clicked     page, case, location     any link into a case study
     Contact Clicked        page, location           the mailto buttons
     Outbound Link Clicked  page, destination, url   LinkedIn, Behance, ...
     Language Switched      page, from, to
     Page Left              page, max_scroll_pct, sections_seen, $duration
                            each time the page goes out of sight
*/
(function () {
  var cfg = window.MP;
  if (!cfg || !cfg.token) return;

  var host = location.hostname;
  var local = host === "localhost" || host === "127.0.0.1" || host === "[::1]" || /\.(localhost|test)$/.test(host);
  var CASES = ["sift", "loadsmart", "cargosense", "terranode", "subjective"];
  // True when the browser says it is driven by automation (Playwright,
  // Selenium, Puppeteer and most AI browsing agents set navigator.webdriver)
  // or names itself headless. A bot built to hide sets neither.
  var automated = navigator.webdriver === true ||
    /HeadlessChrome|PhantomJS|Puppeteer|Playwright|Selenium/i.test(navigator.userAgent);
  var base = { page: cfg.page, lang: cfg.lang, automated: automated };
  // For events sent as the page goes away: skip Mixpanel's batch queue.
  var BEACON = { transport: "sendBeacon", send_immediately: true };

  function props(extra) {
    var p = {};
    for (var k in base) p[k] = base[k];
    for (var j in extra) p[j] = extra[j];
    return p;
  }

  var mp;
  if (local) {
    window.__mpEvents = [];
    mp = {
      track: function (name, p) { window.__mpEvents.push({ event: name, properties: p }); console.info("[mixpanel]", name, p); },
      time_event: function () {}
    };
  } else {
    // Mixpanel's loader stub: calls queue until the library arrives.
    (function (f, b) { if (!b.__SV) { var e, g, i, h; window.mixpanel = b; b._i = []; b.init = function (e, f, c) { function g(a, d) { var b = d.split("."); 2 == b.length && ((a = a[b[0]]), (d = b[1])); a[d] = function () { a.push([d].concat(Array.prototype.slice.call(arguments, 0))); }; } var a = b; "undefined" !== typeof c ? (a = b[c] = []) : (c = "mixpanel"); a.people = a.people || []; a.toString = function (a) { var d = "mixpanel"; "mixpanel" !== c && (d += "." + c); a || (d += " (stub)"); return d; }; a.people.toString = function () { return a.toString(1) + ".people (stub)"; }; i = "disable time_event track track_pageview track_links track_forms track_with_groups add_group set_group remove_group register register_once alias unregister identify name_tag set_config reset opt_in_tracking opt_out_tracking has_opted_in_tracking has_opted_out_tracking clear_opt_in_out_tracking start_batch_senders people.set people.set_once people.unset people.increment people.append people.union people.track_charge people.clear_charges people.delete_user people.remove".split(" "); for (h = 0; h < i.length; h++) g(a, i[h]); var j = "set set_once union unset remove delete".split(" "); a.get_group = function () { function b(c) { d[c] = function () { var call2_args = arguments; var call2 = [c].concat(Array.prototype.slice.call(call2_args, 0)); a.push([e, call2]); }; } for (var d = {}, e = ["get_group"].concat(Array.prototype.slice.call(arguments, 0)), c = 0; c < j.length; c++) b(j[c]); return d; }; b._i.push([e, f, c]); }; b.__SV = 1.2; e = f.createElement("script"); e.type = "text/javascript"; e.async = !0; e.src = "https://cdn.mxpnl.com/libs/mixpanel-2-latest.min.js"; g = f.getElementsByTagName("script")[0]; g.parentNode.insertBefore(e, g); } })(document, window.mixpanel || []);
    window.mixpanel.init(cfg.token, {
      track_pageview: false,       // sent below, with page and lang
      persistence: "localStorage",
      autocapture: false,          // the named events below replace it
      record_sessions_percent: 0   // no session recording
    });
    mp = window.mixpanel;
  }

  mp.track("Page Viewed", props({}));
  mp.time_event("Page Left");

  // Where on the page a link sits, so the same link in the header and the
  // footer can be told apart.
  function location_of(a) {
    if (a.closest("header")) return "header";
    if (a.closest("footer")) return "footer";
    if (a.classList.contains("next")) return "next case";
    if (a.closest(".strip, .hc")) return "screens strip";
    if (a.closest(".case")) return "case list";
    if (a.closest(".hero")) return "hero";
    var s = a.closest("section[id]");
    if (s) return s.id;
    var c = a.closest("section, .band, .cta");
    return c ? (c.className.split(" ")[0] || "body") : "body";
  }

  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var href = a.getAttribute("href");
    var loc = location_of(a);
    var url;
    try { url = new URL(a.href, location.href); } catch (e) { return; }

    if (url.protocol === "mailto:") {
      mp.track("Contact Clicked", props({ location: loc }));
      return;
    }
    if (a.hasAttribute("hreflang")) {
      var to = a.getAttribute("hreflang");
      if (to !== cfg.lang) mp.track("Language Switched", props({ from: cfg.lang, to: to, location: loc }));
      return;
    }
    if (url.origin !== location.origin) {
      var dest = url.hostname.replace(/^www\./, "").split(".")[0];
      mp.track("Outbound Link Clicked", props({ destination: dest, url: url.href, location: loc }), BEACON);
      return;
    }
    if (href && href.charAt(0) === "#") return;
    var parts = url.pathname.split("/").filter(Boolean);
    var slug = parts[parts.length - 1];
    if (CASES.indexOf(slug) !== -1 && slug !== cfg.page) {
      mp.track("Case Study Clicked", props({ "case": slug, location: loc }), BEACON);
    }
  }, true);

  // Read depth: which named sections came on screen, and how far down the page got.
  var seen = [];
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id;
        io.unobserve(en.target);
        if (seen.indexOf(id) !== -1) return;
        seen.push(id);
        mp.track("Section Viewed", props({ section: id, order: seen.length }));
      });
    }, { threshold: 0, rootMargin: "0px 0px -40% 0px" });
    document.querySelectorAll("section[id]").forEach(function (s) { io.observe(s); });
  }

  var maxScroll = 0;
  function onScroll() {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    var pct = h > 0 ? Math.round((window.scrollY / h) * 100) : 100;
    if (pct > maxScroll) maxScroll = Math.min(100, pct);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Sent whenever the page goes out of sight (tab switch, app switch, close,
  // navigation), and re-armed when it comes back, so $duration is the time
  // the page was actually on screen. A visit can therefore send more than one.
  var left = document.visibilityState === "hidden";
  function leave() {
    if (left) return;
    left = true;
    mp.track("Page Left", props({ max_scroll_pct: maxScroll, sections_seen: seen.length }), BEACON);
  }
  window.addEventListener("pagehide", leave);
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") return leave();
    if (left) { left = false; mp.time_event("Page Left"); }
  });
})();
