(function () {
  var script = document.currentScript;
  var root = script ? script.getAttribute("data-root") || "" : "";

  var form = document.getElementById("search-block-form");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var input = document.getElementById("edit-search-block-form-1");
      var query = input ? input.value.trim() : "";
      var target = root + "hledat/";
      if (query) {
        target += "?q=" + encodeURIComponent(query);
      }
      window.location.href = target;
    });
  }

  var results = document.getElementById("search-results");
  if (!results) {
    return;
  }

  var params = new URLSearchParams(window.location.search);
  var query = (params.get("q") || "").trim();
  var input = document.getElementById("edit-search-block-form-1");
  var pageInput = document.getElementById("search-page-input");
  if (input) {
    input.value = query;
  }
  if (pageInput) {
    pageInput.value = query;
  }

  if (!query) {
    results.innerHTML = "<p>Zadejte hledaný výraz.</p>";
    return;
  }

  fetch(root + "search-index.json")
    .then(function (response) {
      return response.json();
    })
    .then(function (pages) {
      var needle = query.toLocaleLowerCase("cs");
      var matches = pages.filter(function (page) {
        return (
          page.title.toLocaleLowerCase("cs").indexOf(needle) !== -1 ||
          page.text.toLocaleLowerCase("cs").indexOf(needle) !== -1
        );
      });

      if (!matches.length) {
        results.innerHTML = "<p>Hledaný výraz nebyl nalezen.</p>";
        return;
      }

      var html = '<ul class="search-results">';
      matches.forEach(function (page) {
        var snippet = page.text.replace(/\s+/g, " ").trim();
        if (snippet.length > 220) {
          snippet = snippet.slice(0, 220) + "…";
        }
        html +=
          '<li><a href="' +
          root +
          page.url +
          '">' +
          page.title +
          '</a><div class="snippet">' +
          snippet +
          "</div></li>";
      });
      html += "</ul>";
      results.innerHTML = html;
    })
    .catch(function () {
      results.innerHTML = "<p>Vyhledávání se nepodařilo načíst.</p>";
    });
})();
