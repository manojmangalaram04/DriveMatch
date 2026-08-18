import axios from 'axios'

const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000/api'

const axiosClient = axios.create({
  baseURL: BASE_URL,
  timeout: 15000,
  headers: { 'Content-Type': 'application/json' },
})

// Normalizes error shape so components can rely on a consistent { message } field
axiosClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      const message = error.response.data?.message || 'Something went wrong on the server.'
      return Promise.reject({ message, field: error.response.data?.field, status: error.response.status })
    }
    if (error.request) {
      return Promise.reject({ message: 'Could not reach the DriveMatch server. Check your connection and try again.' })
    }
    return Promise.reject({ message: error.message || 'An unexpected error occurred.' })
  }
)

export default axiosClient
