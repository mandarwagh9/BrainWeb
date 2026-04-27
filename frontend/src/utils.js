export function formatDuration(seconds) {
  if (!seconds || seconds === 0) return '0s';
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const secs = seconds % 60;
  if (hours > 0) return `${hours}h ${minutes}m`;
  if (minutes > 0) return `${minutes}m ${secs}s`;
  return `${secs}s`;
}

export function formatDate(dateStr) {
  if (!dateStr || dateStr === 'N/A') return 'Unknown';
  try {
    const date = new Date(dateStr);
    return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
  } catch { return dateStr; }
}

export function debounce(fn, delay) {
  let timeout;
  return (...args) => { clearTimeout(timeout); timeout = setTimeout(() => fn(...args), delay); };
}

export function getSafeId(text, prefix = '') {
  if (!text || typeof text !== 'string') return `${prefix}unknown-${Math.random().toString(36).substring(2, 7)}`;
  let id = text.trim().replace(/[^\w\s-]/g, '').replace(/\s+/g, '-').toLowerCase();
  if (id.length > 60) id = id.substring(0, 60);
  if (!id) return `${prefix}empty-${Math.random().toString(36).substring(2, 7)}`;
  return `${prefix}${id}`;
}