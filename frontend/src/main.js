import { api } from './api.js';
import { initGraphView } from './views/graph.js';
import { initTimelineView } from './views/timeline.js';
import { initDashboardView } from './views/dashboard.js';
import { initSearchView } from './views/search.js';

const views = {
  graph: initGraphView,
  timeline: initTimelineView,
  dashboard: initDashboardView,
  search: initSearchView
};

function navigate(viewName) {
  document.querySelectorAll('.view').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('.nav-link').forEach(el => el.classList.remove('active'));
  const viewEl = document.getElementById(`view-${viewName}`);
  const navLink = document.querySelector(`.nav-link[data-view="${viewName}"]`);
  if (viewEl) viewEl.classList.add('active');
  if (navLink) navLink.classList.add('active');
  const initFn = views[viewName];
  if (initFn) initFn();
}

function initRouter() {
  const hash = window.location.hash.slice(1) || 'graph';
  navigate(hash);
  window.addEventListener('hashchange', () => {
    const viewName = window.location.hash.slice(1) || 'graph';
    navigate(viewName);
  });
}

function initNavigation() {
  document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      window.location.hash = link.dataset.view;
    });
  });
}

function initUpload() {
  const fileInput = document.getElementById('fileInput');
  const uploadBtn = document.getElementById('uploadBtn');
  uploadBtn.addEventListener('click', () => fileInput.click());
  fileInput.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    try {
      uploadBtn.textContent = 'Processing...';
      await api.extract(file);
      uploadBtn.textContent = 'Uploaded!';
      setTimeout(() => { uploadBtn.textContent = 'Upload History'; navigate('graph'); }, 1500);
    } catch (err) {
      alert('Upload failed: ' + err.message);
      uploadBtn.textContent = 'Upload History';
    }
  });
}

document.addEventListener('DOMContentLoaded', () => { initRouter(); initNavigation(); initUpload(); });