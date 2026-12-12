// Theme toggle. The only script on the site; no tracking, no network requests.
(function () {
  var root = document.documentElement;
  var button = document.getElementById("theme-toggle");
  if (!button) return;
  var query = window.matchMedia("(prefers-color-scheme: dark)");

  function isDark() {
    var set = root.dataset.theme;
    return set ? set === "dark" : query.matches;
  }
  function render() {
    var dark = isDark();
    button.textContent = dark ? "Light mode" : "Dark mode";
    button.setAttribute("aria-pressed", dark ? "true" : "false");
  }
  button.addEventListener("click", function () {
    var next = isDark() ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("theme", next); } catch (e) {}
    render();
  });
  query.addEventListener("change", render);
  render();
})();
