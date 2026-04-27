import { api } from '../api.js';
import { formatDuration } from '../utils.js';

export async function initDashboardView() {
  const container = document.getElementById('dashboard-container');
  try {
    const [overview, topChannels, daily] = await Promise.all([api.stats.overview(), api.stats.topChannels(10), api.stats.daily()]);
    if (overview.total_videos === 0) { container.innerHTML = '<p style="color:#b0b0b0;padding:20px">No stats. Upload your history first.</p>'; return; }
    const watchHours = Math.round(overview.total_watch_time_seconds / 3600);
    container.innerHTML = `
      <div class="stats-grid">
        <div class="stat-card"><h3>Total Videos</h3><div class="value">${overview.total_videos.toLocaleString()}</div></div>
        <div class="stat-card"><h3>Channels</h3><div class="value">${overview.total_channels.toLocaleString()}</div></div>
        <div class="stat-card"><h3>Watch Time</h3><div class="value">${watchHours.toLocaleString()}h</div></div>
        <div class="stat-card"><h3>Avg/Day</h3><div class="value">${Math.round(overview.total_videos / (daily.length || 1))}</div></div>
      </div>
      <div class="dashboard-section"><h3>Top Channels</h3><div class="channels-list" id="top-channels"></div></div>
      <div class="dashboard-section"><h3>Daily Activity (Last 30 Days)</h3><div class="activity-chart" id="activity-chart"></div></div>`;
    const channelsList = document.getElementById('top-channels');
    topChannels.forEach((ch, i) => { const row = document.createElement('div'); row.className = 'channel-row'; row.innerHTML = `<span class="rank">#${i+1}</span><span class="name">${ch.channel_name}</span><span class="count">${ch.video_count} videos</span><span class="time">${formatDuration(ch.total_watch_time)}</span>`; channelsList.appendChild(row); });
    const chartContainer = document.getElementById('activity-chart'), last30 = daily.slice(-30), maxDaily = Math.max(...last30.map(d => d.video_count), 1);
    chartContainer.innerHTML = `<div class="bar-chart">${last30.map(d => `<div class="bar" style="height:${(d.video_count/maxDaily)*100}%" title="${d.date}: ${d.video_count} videos"></div>`).join('')}</div>`;
  } catch (err) { console.error('Dashboard error:', err); container.innerHTML = '<p style="color:#ff6b6b;padding:20px">Error loading dashboard.</p>'; }
}