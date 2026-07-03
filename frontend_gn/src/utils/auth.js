/**
 * Utilitaires d'authentification — délègue à sessionStorage.js
 */

import {
  getAuthToken,
  saveAuthToken,
  clearAuthData,
  isAuthenticated,
  getUserData,
  saveUserData,
} from './sessionStorage'

export { getAuthToken, isAuthenticated }

export const setAuthToken = saveAuthToken
export const getUserInfo = getUserData
export const setUserInfo = saveUserData
export const removeAuthToken = clearAuthData
export const removeUserInfo = clearAuthData
export const logout = clearAuthData
