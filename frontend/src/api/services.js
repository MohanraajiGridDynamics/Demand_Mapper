import api from './axios';

// Candidates API
export const candidatesAPI = {
  getAll: () => api.get('/candidates'),
  getBench: () => api.get('/candidates/bench'),
  getById: (id) => api.get(`/candidates/${id}`),
  create: (data) => api.post('/candidates', data),
  update: (id, data) => api.put(`/candidates/${id}`, data),
  delete: (id) => api.delete(`/candidates/${id}`),
};

// Demands API
export const demandsAPI = {
  getAll: () => api.get('/demands'),
  getOpen: () => api.get('/demands/open'),
  getById: (id) => api.get(`/demands/${id}`),
  create: (data) => api.post('/demands', data),
  update: (id, data) => api.put(`/demands/${id}`, data),
  delete: (id) => api.delete(`/demands/${id}`),
};

// Matching API
export const matchingAPI = {
  runMatching: (threshold = 6.0, sendNotifications = true) =>
    api.post('/matching/run', null, {
      params: { threshold, send_notifications: sendNotifications },
    }),
  getAll: (skip = 0, limit = 100) =>
    api.get('/matching', { params: { skip, limit } }),
  getCandidateMatches: (candidateId) =>
    api.get(`/matching/candidate/${candidateId}`),
  getDemandMatches: (demandId) =>
    api.get(`/matching/demand/${demandId}`),
};

// Sync API
export const syncAPI = {
  syncCandidates: () => api.post('/sync/candidates'),
  syncDemands: () => api.post('/sync/demands'),
  syncAll: () => api.post('/sync/all'),
};

// Settings API
export const settingsAPI = {
  get: () => api.get('/settings'),
  update: (data) => api.put('/settings', data),
};
