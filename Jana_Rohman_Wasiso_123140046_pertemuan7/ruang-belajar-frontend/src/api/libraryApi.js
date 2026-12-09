const base = '/api/v1'

async function request(path, options) {
  let response
  try {
    response = await fetch(`${base}${path}`, {
      ...options,
      headers: options?.body ? { 'Content-Type': 'application/json' } : undefined,
    })
  } catch {
    throw new Error('Tidak dapat terhubung ke API. Jalankan server Pyramid di port 6544.')
  }
  if (response.status === 204) return null
  let data
  try { data = await response.json() } catch { data = null }
  if (!response.ok) {
    const details = data?.errors && Object.entries(data.errors)
      .map(([field, messages]) => `${field}: ${messages.join(', ')}`).join(' · ')
    throw new Error(details || data?.error || `Permintaan gagal (HTTP ${response.status}).`)
  }
  return data
}

function entity(path) {
  return {
    list: async () => (await request(path)).items,
    get: (id) => request(`${path}/${id}`),
    create: (values) => request(path, { method: 'POST', body: JSON.stringify(values) }),
    update: (id, values) => request(`${path}/${id}`, { method: 'PUT', body: JSON.stringify(values) }),
    remove: (id) => request(`${path}/${id}`, { method: 'DELETE' }),
  }
}

export const categoryApi = entity('/categories')
export const resourceApi = entity('/resources')
