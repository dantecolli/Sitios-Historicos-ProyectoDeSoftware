import axios from 'axios'

// Configurar la URL base de la API
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api'

// Crear instancia de axios
const apiClient = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Interceptor para manejar errores globalmente
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

// ==================== HELLO ====================

export const getHello = () => {
  return apiClient.get('')
}

// ==================== SITIOS ====================

/**
 * Obtiene todos los sitios con filtros y paginación
 */
export const getSitios = (params = {}) => {
  return apiClient.get('/sites', { params })
}

/**
 * Obtiene un sitio por ID
 */
export const getSitioById = (id) => {
  return apiClient.get(`/sites/${id}`)
}

/**
 * Obtiene los sitios más visitados
 */
export const getSitiosMasVisitados = (limit = 5) => {
  return apiClient.get('/sites/visits', { params: { limit } })
}

/**
 * Obtiene los sitios mejor puntuados
 */
export const getSitiosMejorPuntuados = (limit = 5) => {
  return apiClient.get('/sites/stars', { params: { limit } })
}

// ==================== RESEÑAS ====================

/**
 * Obtiene las reseñas de un sitio
 */
export const getReviews = (siteId, params = {}) => {
  return apiClient.get(`/sites/${siteId}/reviews`, { params })
}

/**
 * Crea una nueva reseña
 */
export const createReview = (siteId, data) => {
  return apiClient.post(`/sites/${siteId}/reviews`, data)
}

// ==================== TAGS ====================

/**
 * Obtiene todos los tags
 */
export const getTags = () => {
  return apiClient.get('/tags')
}

// ==================== FAVORITOS ====================

/**
 * Agrega un sitio a favoritos
 */
export const addFavorito = (siteId) => {
  return apiClient.post(`/sites/${siteId}/favorite`)
}

/**
 * Remueve un sitio de favoritos
 */
export const removeFavorito = (siteId) => {
  return apiClient.delete(`/sites/${siteId}/favorite`)
}

/**
 * Obtiene los sitios favoritos del usuario
 */
export const getFavoritos = () => {
  return apiClient.get('/me/favorites')
}

export default apiClient
