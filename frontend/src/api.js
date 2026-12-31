const API = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

export async function api(path, options = {}) {
  const response = await fetch(`${API}/api/v1${path}`, {
    ...options,
    headers: { Authorization: `Bearer ${sessionStorage.getItem('key')}`, ...options.headers },
  })
  if (!response.ok) {
    const body = await response.json().catch(() => ({}))
    throw new Error(typeof body.detail === 'string' ? body.detail : `Error ${response.status}`)
  }
  return response.status === 204 ? null : response.json()
}
