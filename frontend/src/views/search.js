import { api } from '../api.js';
import { debounce, formatDate } from '../utils.js';

export function initSearchView() {
  const searchInput = document.getElementById('searchInput'), resultsContainer = document.getElementById('search-results');
  if (!searchInput) return;
  const performSearch = debounce(async (query) => {
    if (!query || query.length < 2) { resultsContainer.innerHTML = '<p style="color:#b0b0b0">Type at least 2 characters to search...</p>'; return; }
    try {
      const results = await api.videos.search(query);
      if (results.length === 0) { resultsContainer.innerHTML = '<p style="color:#b0b0b0">No results found.</p>'; return; }
      resultsContainer.innerHTML = results.map(v => `<div class="search-result"><h4><a href="${v.url}" target="_blank" style="color:var(--accent);text-decoration:none">${v.title}</a></h4><p>Channel: ${v.channel_id.replace('channel-','')}</p><p>Watched: ${formatDate(v.watched_at)}</p></div>`).join('');
    } catch (err) { console.error('Search error:', err); resultsContainer.innerHTML = '<p style="color:#ff6b6b">Search failed.</p>'; }
  }, 300);
  searchInput.addEventListener('input', (e) => performSearch(e.target.value));
}