import React from 'react';
import { Bell, CheckCircle, AlertCircle, Info, AlertTriangle } from 'lucide-react';
import { useToast } from '../context/ToastContext';
import notificationService from '../services/notificationService';

/**
 * Composant de test pour les notifications
 * Ce composant permet de tester les deux types de notifications :
 * 1. Toast notifications (temporaires)
 * 2. Notifications persistantes (stockées en BD)
 */
const TestNotifications = () => {
  const toast = useToast();

  const handleTestToast = (type) => {
    const messages = {
      success: 'Opération réussie avec succès !',
      error: 'Une erreur est survenue lors de l\'opération',
      warning: 'Attention, cette action nécessite une confirmation',
      info: 'Voici une information importante'
    };

    const titles = {
      success: 'Succès',
      error: 'Erreur',
      warning: 'Attention',
      info: 'Information'
    };

    switch (type) {
      case 'success':
        toast.showSuccess(messages[type], titles[type]);
        break;
      case 'error':
        toast.showError(messages[type], titles[type]);
        break;
      case 'warning':
        toast.showWarning(messages[type], titles[type]);
        break;
      case 'info':
        toast.showInfo(messages[type], titles[type]);
        break;
    }
  };

  const handleCreatePersistentNotification = async () => {
    try {
      await notificationService.createTestNotification();
      toast.showSuccess('Notification persistante créée avec succès !');
    } catch (error) {
      console.error('Erreur:', error);
      toast.showError('Erreur lors de la création de la notification');
    }
  };

  return (
    <div className="card-pro p-6 space-y-6">
      <div>
        <h2 className="text-xl font-bold text-gray-800 mb-2">Test des Notifications</h2>
        <p className="text-sm text-gray-600">
          Testez les différents types de notifications du système
        </p>
      </div>

      {/* Toast Notifications */}
      <div className="space-y-3">
        <h3 className="text-lg font-bold text-gray-700 flex items-center">
          <Bell size={20} className="mr-2 text-blue-600" />
          Notifications Toast (Temporaires)
        </h3>
        <p className="text-sm text-gray-600 mb-3">
          Ces notifications apparaissent temporairement en haut à droite de l'écran
        </p>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
          <button
            onClick={() => handleTestToast('success')}
            className="flex items-center justify-center space-x-2 px-4 py-3 bg-green-500 hover:bg-green-600 text-white rounded-lg transition-all duration-200 shadow-md hover:shadow-lg transform hover:-translate-y-0.5 active:scale-95"
          >
            <CheckCircle size={18} />
            <span className="font-bold text-sm">Succès</span>
          </button>

          <button
            onClick={() => handleTestToast('error')}
            className="flex items-center justify-center space-x-2 px-4 py-3 bg-red-500 hover:bg-red-600 text-white rounded-lg transition-all duration-200 shadow-md hover:shadow-lg transform hover:-translate-y-0.5 active:scale-95"
          >
            <AlertCircle size={18} />
            <span className="font-bold text-sm">Erreur</span>
          </button>

          <button
            onClick={() => handleTestToast('warning')}
            className="flex items-center justify-center space-x-2 px-4 py-3 bg-yellow-500 hover:bg-yellow-600 text-white rounded-lg transition-all duration-200 shadow-md hover:shadow-lg transform hover:-translate-y-0.5 active:scale-95"
          >
            <AlertTriangle size={18} />
            <span className="font-bold text-sm">Attention</span>
          </button>

          <button
            onClick={() => handleTestToast('info')}
            className="flex items-center justify-center space-x-2 px-4 py-3 bg-blue-500 hover:bg-blue-600 text-white rounded-lg transition-all duration-200 shadow-md hover:shadow-lg transform hover:-translate-y-0.5 active:scale-95"
          >
            <Info size={18} />
            <span className="font-bold text-sm">Info</span>
          </button>
        </div>
      </div>

      {/* Persistent Notifications */}
      <div className="space-y-3 pt-6 border-t border-gray-200">
        <h3 className="text-lg font-bold text-gray-700 flex items-center">
          <Bell size={20} className="mr-2 text-purple-600" />
          Notifications Persistantes
        </h3>
        <p className="text-sm text-gray-600 mb-3">
          Ces notifications sont stockées dans la base de données et accessibles via le menu notifications
        </p>
        <button
          onClick={handleCreatePersistentNotification}
          className="w-full md:w-auto px-6 py-3 bg-gradient-to-r from-purple-600 to-purple-700 hover:from-purple-700 hover:to-purple-800 text-white rounded-lg transition-all duration-200 shadow-md hover:shadow-lg transform hover:-translate-y-0.5 active:scale-95 font-bold"
        >
          Créer une notification de test
        </button>
      </div>

      <div className="bg-blue-50 border-l-4 border-blue-500 p-4 rounded">
        <div className="flex items-start">
          <Info size={20} className="text-blue-600 mr-3 mt-0.5 flex-shrink-0" />
          <div>
            <p className="text-sm font-bold text-blue-900">Information</p>
            <p className="text-xs text-blue-700 mt-1">
              Les notifications Toast disparaissent automatiquement après 5 secondes.
              Les notifications persistantes restent disponibles jusqu'à ce qu'elles soient supprimées.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TestNotifications;

