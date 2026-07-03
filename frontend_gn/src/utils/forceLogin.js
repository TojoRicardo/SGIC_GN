// src/utils/forceLogin.js

import { getAuthToken, saveAuthToken, saveUserData } from './sessionStorage'

/**
 * Force la connexion avec le compte demo
 */
export function forceLogin() {
  console.log('Force login with demo account...')

  try {
    const demoUser = {
      id: 1,
      nom: 'Administrateur',
      prenom: 'Demo',
      email: 'admin@gendarmerie.mg',
      role: 'Administrateur',
      avatar: null,
      last_login: new Date().toISOString(),
      is_active: true,
    }

    const mockToken = `mock_token_${demoUser.id}_${Date.now()}`

    saveAuthToken(mockToken)
    saveUserData(demoUser)
    localStorage.setItem('sgic_mock_users', JSON.stringify([demoUser]))

    console.log('Demo account logged in successfully')
    return true
  } catch (error) {
    console.error('Error during force login:', error)
    return false
  }
}

/**
 * Vérifier si l'utilisateur est connecté, sinon forcer la connexion demo
 */
export function ensureAuthenticated() {
  const token = getAuthToken()
  const userData = localStorage.getItem('user_data')

  if (!token || !userData) {
    console.log('No authentication found, forcing demo login...')
    return forceLogin()
  }

  return true
}

if (typeof window !== 'undefined') {
  window.forceLogin = forceLogin
  window.ensureAuthenticated = ensureAuthenticated
}

export default {
  forceLogin,
  ensureAuthenticated,
}
