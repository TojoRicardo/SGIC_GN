/**
 * Compatibilité — délègue à sessionStorage.js (source unique des tokens JWT).
 * @deprecated Importer depuis '../utils/sessionStorage' directement.
 */

export {
  saveAuthToken,
  getAuthToken,
  saveUserData,
  getUserData,
  saveRefreshToken,
  getRefreshToken,
  clearAuthData,
  isAuthenticated,
  getCurrentSessionId,
} from './sessionStorage'
