```{=html}
<% const categories = [...new Set(items.flatMap(item => item.categories || []))].sort((a, b) => a.localeCompare(b, 'zh-CN')); %>
<main class="home">
  <a href="index.xml" class="rss" aria-label="订阅 RSS">RSS</a>
  <div class="tools">
    <div id="quarto-search" role="search"></div>
    <select id="category" aria-label="按分类筛选" hidden>
      <option value="">全部分类</option>
      <% for (const category of categories) { %>
        <option value="<%- category %>"><%- category %></option>
      <% } %>
    </select>
  </div>
  <div class="list">
    <% for (const [index, item] of items.entries()) { %>
      <article class="entry" <%= metadataAttrs(item) %>>
        <a href="<%- item.path %>" class="no-external">
          <div class="meta">
            <time datetime="<%- item.date %>"><%- item.date %></time>
            <span><%- (item.categories || []).join(' · ') %></span>
          </div>
          <h2 class="listing-title"><%- item.title %></h2>
          <% if (index === 0 && item.description) { %>
            <div class="intro"><%= item.description %></div>
          <% } %>
        </a>
      </article>
    <% } %>
  </div>
</main>
<script>
  const category = document.getElementById('category');
  const options = document.getElementById('quarto-search-options');
  const config = JSON.parse(options.textContent);
  config.language['search-text-placeholder'] = '搜索文章';
  options.textContent = JSON.stringify(config);
  function syncCategory() {
    category.value = new URLSearchParams(location.hash.slice(1)).get('category') || '';
    if (category.selectedIndex < 0) category.value = '';
    if (!category.value) window['quarto-listings']['listing-listing'].filter();
  }
  category.addEventListener('change', () => {
    location.hash = 'category=' + encodeURIComponent(category.value);
  });
  window.addEventListener('hashchange', syncCategory);
  window.addEventListener('DOMContentLoaded', () => {
    syncCategory();
    category.hidden = false;
  });
</script>
```
