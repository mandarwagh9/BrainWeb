import { api } from '../api.js';

export async function initTimelineView() {
  const container = document.getElementById('timeline-container');
  try {
    const timeline = await api.history.timeline();
    if (Object.keys(timeline).length === 0) { container.innerHTML = '<p style="color:#b0b0b0;padding:20px">No timeline. Upload your history first.</p>'; return; }
    const maxCount = Math.max(...Object.values(timeline));
    const days = Object.keys(timeline).sort();
    container.innerHTML = `
      <div class="timeline-stats"><div class="stat-card"><h3>Total Days</h3><div class="value">${days.length}</div></div>
      <div class="stat-card"><h3>Most Active</h3><div class="value">${Math.max(...Object.values(timeline))} videos</div></div></div>
      <h3 style="margin:20px 0 10px">Activity Heatmap</h3>
      <div class="timeline-grid" id="timeline-grid"></div>
      <div class="timeline-legend"><span>Less</span><div class="timeline-day"></div><div class="timeline-day level-1"></div><div class="timeline-day level-2"></div><div class="timeline-day level-3"></div><div class="timeline-day level-4"></div><span>More</span></div>`;
    const grid = document.getElementById('timeline-grid');
    const today = new Date(), oneYearAgo = new Date(today.getTime() - 365 * 24 * 60 * 60 * 1000);
    for (let d = new Date(oneYearAgo); d <= today; d.setDate(d.getDate() + 1)) {
      const dateStr = d.toISOString().split('T')[0], count = timeline[dateStr] || 0;
      let level = count > 0 ? 1 : 0; if (count > maxCount * 0.25) level = 2; if (count > maxCount * 0.5) level = 3; if (count > maxCount * 0.75) level = 4;
      const dayEl = document.createElement('div'); dayEl.className = `timeline-day level-${level}`; dayEl.title = `${dateStr}: ${count} videos`; grid.appendChild(dayEl);
    }
  } catch (err) { console.error('Timeline error:', err); container.innerHTML = '<p style="color:#ff6b6b;padding:20px">Error loading timeline.</p>'; }
}