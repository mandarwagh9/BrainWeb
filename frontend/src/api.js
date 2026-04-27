const API_BASE = '/api';

async function fetchJSON(url, options = {}) {
  const response = await fetch(`${API_BASE}${url}`, {
    ...options,
    headers: { 'Content-Type': 'application/json', ...options.headers }
  });
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }
  return response.json();
}

export const api = {
  videos: {
    list: (skip = 0, limit = 100, channelId = null) => {
      let url = `/videos?skip=${skip}&limit=${limit}`;
      if (channelId) url += `&channel_id=${channelId}`;
      return fetchJSON(url);
    },
    get: (id) => fetchJSON(`/videos/${id}`),
    search: (q) => fetchJSON(`/videos/search?q=${encodeURIComponent(q)}`)
  },
  channels: {
    list: () => fetchJSON('/channels'),
    get: (id) => fetchJSON(`/channels/${id}`),
    videos: (id) => fetchJSON(`/channels/${id}/videos`)
  },
  history: {
    list: (skip = 0, limit = 100, startDate = null, endDate = null) => {
      let url = `/history?skip=${skip}&limit=${limit}`;
      if (startDate) url += `&start_date=${startDate}`;
      if (endDate) url += `&end_date=${endDate}`;
      return fetchJSON(url);
    },
    timeline: () => fetchJSON('/history/timeline')
  },
  stats: {
    overview: () => fetchJSON('/stats/overview'),
    topChannels: (limit = 10) => fetchJSON(`/stats/top-channels?limit=${limit}`),
    daily: () => fetchJSON('/stats/daily')
  },
  extract: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await fetch(`${API_BASE}/extract`, { method: 'POST', body: formData });
    if (!response.ok) throw new Error('Extraction failed');
    return response.json();
  }
};