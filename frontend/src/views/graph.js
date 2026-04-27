import * as d3 from 'd3';
import { api } from '../api.js';

let nodes = [], links = [], simulation, svg, g, tooltip, linkElements, nodeElements;

function getNodeRadius(group) { return { internet: 35, website: 25, channel: 18, video: 10 }[group] || 12; }

function getSafeId(text, prefix = "") {
  if (!text || typeof text !== 'string') return `${prefix}unknown-${Math.random()}`;
  let id = text.trim().replace(/[^\w\s-]/g, '').replace(/\s+/g, '-').toLowerCase();
  if (id.length > 60) id = id.substring(0, 60);
  return id ? `${prefix}${id}` : `${prefix}empty-${Math.random()}`;
}

async function processGraphData() {
  const videos = await api.videos.list(0, 500);
  const channels = await api.channels.list();
  const nodeMap = new Map();

  const internetNode = { id: "Internet", group: "internet", name: "The Internet" };
  nodes.push(internetNode); nodeMap.set(internetNode.id, internetNode);

  const youtubeNode = { id: "YouTube", group: "website", name: "YouTube" };
  nodes.push(youtubeNode); nodeMap.set(youtubeNode.id, youtubeNode);
  links.push({ source: internetNode.id, target: youtubeNode.id });

  for (const channel of channels) {
    if (!nodeMap.has(channel.id)) { nodeMap.set(channel.id, { ...channel, group: "channel" }); nodes.push(nodeMap.get(channel.id)); links.push({ source: youtubeNode.id, target: channel.id }); }
  }

  for (const video of videos) {
    if (!nodeMap.has(video.id)) {
      const videoNode = { id: video.id, group: "video", name: video.title, data: { url: video.url, watchedAt: video.watched_at } };
      nodeMap.set(video.id, videoNode); nodes.push(videoNode); links.push({ source: video.channel_id, target: video.id });
    }
  }
  console.log(`Graph: ${nodes.length} nodes, ${links.length} links`);
}

function initGraph() {
  const container = document.getElementById('graph-container');
  const width = container.clientWidth, height = container.clientHeight;
  d3.select('#graph-container svg').remove();
  svg = d3.select('#graph-container').append('svg').attr('width', width).attr('height', height);
  g = svg.append('g');
  tooltip = d3.select('#tooltip');
  const colorScale = d3.scaleOrdinal(d3.schemeCategory10).domain(["internet", "website", "channel", "video"]);
  simulation = d3.forceSimulation(nodes)
    .force("link", d3.forceLink(links).id(d => d.id).distance(80).strength(0.9))
    .force("charge", d3.forceManyBody().strength(-350))
    .force("center", d3.forceCenter(width / 2, height / 2))
    .force("collide", d3.forceCollide().radius(d => getNodeRadius(d.group) + 8).iterations(3));

  const zoom = d3.zoom().scaleExtent([0.1, 10]).on('zoom', (event) => { g.attr('transform', event.transform); nodeElements.selectAll('text').style('display', event.transform.k > 0.4 ? 'inline' : 'none'); });
  svg.call(zoom);

  linkElements = g.append('g').attr('class', 'links').selectAll('line').data(links).join('line').attr('class', 'link');
  nodeElements = g.append('g').attr('class', 'nodes').selectAll('g.node').data(nodes, d => d.id).join('g').attr('class', 'node')
    .call(d3.drag().on('start', (e, d) => { if (!e.active) simulation.alphaTarget(0.3).restart(); d.fx = d.x; d.fy = d.y; })
      .on('drag', (e, d) => { d.fx = e.x; d.fy = e.y; })
      .on('end', (e, d) => { if (!e.active) simulation.alphaTarget(0); d.fx = null; d.fy = null; }));

  nodeElements.append('circle').attr('r', d => getNodeRadius(d.group)).attr('fill', d => colorScale(d.group));
  nodeElements.append('text').attr('y', d => -(getNodeRadius(d.group) + 6)).text(d => (d.name || d.id).substring(0, 20)).style('display', 'none');
  nodeElements.on('mouseover', (e, d) => { tooltip.style('opacity', 1).html(`<strong>${d.name || d.id}</strong><br/>Type: ${d.group}${d.data?.url ? `<br/><a href="${d.data.url}" target="_blank" style="color:#80bfff">Open</a>` : ''}`); linkElements.style('stroke-opacity', l => l.source.id === d.id || l.target.id === d.id ? 1 : 0.2); nodeElements.style('opacity', n => n.id === d.id || isConnected(d, n) ? 1 : 0.3); })
    .on('mousemove', (e) => tooltip.style('left', (e.pageX + 15) + 'px').style('top', (e.pageY + 15) + 'px'))
    .on('mouseout', () => { tooltip.style('opacity', 0); linkElements.style('stroke-opacity', 0.5); nodeElements.style('opacity', 1); });

  simulation.on('tick', () => { linkElements.attr('x1', d => d.source.x).attr('y1', d => d.source.y).attr('x2', d => d.target.x).attr('y2', d => d.target.y); nodeElements.attr('transform', d => `translate(${d.x},${d.y})`); });
}

function isConnected(a, b) { return links.some(l => (l.source.id === a.id && l.target.id === b.id) || (l.source.id === b.id && l.target.id === a.id)); }

export async function initGraphView() {
  nodes = []; links = [];
  try { await processGraphData(); initGraph(); }
  catch (err) { console.error('Graph init error:', err); document.getElementById('graph-container').innerHTML = '<p style="color:#ff6b6b;padding:20px">Error loading graph. Upload your history first.</p>'; }
}