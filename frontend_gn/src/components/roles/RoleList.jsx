import React from 'react'
import { Edit, Trash2, Eye, ShieldCheck, Users, Key } from 'lucide-react'

const RoleList = ({ roles, onView, onEdit, onDelete, loading = false }) => {
  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Chargement des rôles...</p>
        </div>
      </div>
    )
  }

  if (!roles || roles.length === 0) {
    return (
      <div className="text-center py-12 bg-gray-50 rounded-xl border-2 border-dashed border-gray-300">
        <ShieldCheck size={48} className="mx-auto text-gray-400 mb-4" />
        <p className="text-gray-600 font-medium">Aucun rôle trouvé</p>
        <p className="text-sm text-gray-500 mt-1">Créez votre premier rôle pour commencer</p>
      </div>
    )
  }

  return (
    <div className="space-y-4">
      {roles.map((role) => (
        <div
          key={role.id}
          className="bg-white rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 p-6 border border-gray-100"
          onMouseEnter={(e) => e.currentTarget.style.borderColor = '#185CD6'}
          onMouseLeave={(e) => e.currentTarget.style.borderColor = '#f3f4f6'}
        >
          <div className="flex items-start justify-between mb-4">
            <div className="flex items-center space-x-3 flex-1">
              <div className="w-12 h-12 rounded-xl flex items-center justify-center border-2" 
                   style={{ backgroundColor: '#185CD61A', color: '#185CD6', borderColor: '#185CD640' }}>
                <ShieldCheck size={24} />
              </div>
              <div className="flex-1">
                <div className="flex items-center space-x-2">
                  <h3 className="text-lg font-bold text-gray-900">{role.name}</h3>
                  {!role.is_active && (
                    <span className="px-2 py-1 bg-gray-100 text-gray-600 text-xs font-medium rounded-full">
                      Inactif
                    </span>
                  )}
                </div>
                <p className="text-sm text-gray-600 mt-1 line-clamp-2">
                  {role.description || 'Aucune description'}
                </p>
              </div>
            </div>

            <div className="flex items-center space-x-2">
              <button
                onClick={() => onView(role)}
                className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                title="Voir les détails"
              >
                <Eye size={18} className="text-gray-600" />
              </button>
              <button
                onClick={() => onEdit(role)}
                className="p-2 hover:bg-blue-50 rounded-lg transition-colors"
                title="Modifier"
              >
                <Edit size={18} className="text-blue-600" />
              </button>
              <button
                onClick={() => onDelete(role)}
                className="p-2 hover:bg-red-50 rounded-lg transition-colors"
                title="Supprimer"
              >
                <Trash2 size={18} className="text-red-600" />
              </button>
            </div>
          </div>

          {/* Statistiques */}
          <div className="grid grid-cols-2 gap-3 pt-4 border-t border-gray-200">
            <div className="rounded-lg p-3 border" style={{ backgroundColor: '#185CD60D', borderColor: '#185CD630' }}>
              <div className="flex items-center justify-between">
                <Users size={18} style={{ color: '#185CD6' }} />
                <span className="text-2xl font-bold" style={{ color: '#185CD6' }}>
                  {role.users_count || 0}
                </span>
              </div>
              <p className="text-xs font-medium mt-1" style={{ color: '#185CD6' }}>Utilisateurs</p>
            </div>

            <div className="rounded-lg p-3 border" style={{ backgroundColor: '#185CD60D', borderColor: '#185CD630' }}>
              <div className="flex items-center justify-between">
                <Key size={18} style={{ color: '#185CD6' }} />
                <span className="text-2xl font-bold" style={{ color: '#185CD6' }}>
                  {role.permissions_count || 0}
                </span>
              </div>
              <p className="text-xs font-medium mt-1" style={{ color: '#185CD6' }}>Permissions</p>
            </div>
          </div>
        </div>
      ))}
    </div>
  )
}

export default RoleList

