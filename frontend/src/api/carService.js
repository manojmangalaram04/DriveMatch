import axiosClient from './axiosClient'

export const getMeta = () => axiosClient.get('/meta').then((res) => res.data)

export const getRecommendations = (preferences) =>
  axiosClient.post('/recommend', preferences).then((res) => res.data)

export const getCarDetail = (carId) =>
  axiosClient.get(`/cars/${carId}`).then((res) => res.data)

export const listCars = (params = {}) =>
  axiosClient.get('/cars', { params }).then((res) => res.data)
