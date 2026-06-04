const path = require('path');

// Compatibility layer for older Feishu skills that expect ../feishu-common/index.js.
// It delegates token loading to feishu-doc's existing lib/auth.js and adds a small
// fetch wrapper that injects Authorization and raises useful HTTP errors.
const { getTenantAccessToken } = require('../feishu-doc-1.2.7/lib/auth');

async function getToken(forceRefresh = false) {
  return getTenantAccessToken(forceRefresh);
}

async function fetchWithAuth(url, options = {}) {
  const token = await getToken();
  const headers = Object.assign({}, options.headers || {}, {
    Authorization: `Bearer ${token}`,
  });
  const res = await fetch(url, Object.assign({}, options, { headers }));
  if (!res.ok) {
    let body = '';
    try { body = await res.text(); } catch (_) {}
    throw new Error(`HTTP ${res.status} ${res.statusText}${body ? `: ${body}` : ''}`);
  }
  return res;
}

module.exports = {
  getToken,
  fetchWithAuth,
  getTenantAccessToken,
};
