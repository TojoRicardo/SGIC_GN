import React, { useState, useEffect } from 'react'
import { ShieldCheck, Key, Save, X } from 'lucide-react'
import PermissionCategory from './PermissionCategory'
import { fetchPermissions } from '../../services/authService'

const RoleForm = ({ role, onSubmit, onCancel, loading = false }) => {
  // Fonction pour extraire les IDs de permissions
  const extractPermissionIds = (roleData) => {
    if (!roleData) return []
    
    // Si roleData.permissions existe et est un tableau
    if (roleData.permissions && Array.isArray(roleData.permissions)) {
      return roleData.permissions.map(p => {
        // Si c'est un objet avec 'id'
        if (typeof p === 'object' && p.id) {
          return p.id
        }
        // Si c'est un nombre (ID direct)
        if (typeof p === 'number') {
          return p
        }
        // Si c'est un string qui ressemble à un ID
        if (typeof p === 'string' && !isNaN(p)) {
          return parseInt(p, 10)
        }
        return null
      }).filter(id => id !== null)
    }
    
    // Si permission_ids existe directement
    if (roleData.permission_ids && Array.isArray(roleData.permission_ids)) {
      return roleData.permission_ids.map(id => typeof id === 'number' ? id : parseInt(id, 10)).filter(id => !isNaN(id))
    }
    
    return []
  }

  const [formData, setFormData] = useState({
    name: role?.name || '',
    description: role?.description || '',
    is_active: role?.is_active !== undefined ? role.is_active : true,
    permission_ids: extractPermissionIds(role)
  })

  // Mettre à jour formData de base (nom, description, is_active) quand role change
  // Les permission_ids seront mis à jour dans l'autre useEffect quand permissions seront disponibles
  useEffect(() => {
    if (role) {
      setFormData(prev => ({
        ...prev,
        name: role.name || prev.name || '',
        description: role.description || prev.description || '',
        is_active: role.is_active !== undefined ? role.is_active : (prev.is_active !== undefined ? prev.is_active : true),
      }))
    }
  }, [role?.name, role?.description, role?.is_active])

  const [permissions, setPermissions] = useState([])
  const [loadingPermissions, setLoadingPermissions] = useState(true)
  const [errors, setErrors] = useState({})

  // Charger les permissions disponibles
  useEffect(() => {
    const loadPermissions = async () => {
      try {
        setLoadingPermissions(true)
        const permsData = await fetchPermissions()
        // fetchPermissions peut retourner un objet ou un tableau directement
        const perms = Array.isArray(permsData) ? permsData : (permsData.permissions || permsData || [])
        console.log('📋 Permissions disponibles chargées:', perms.length, 'permissions')
        setPermissions(perms)
      } catch (error) {
        console.error('Erreur lors du chargement des permissions:', error)
      } finally {
        setLoadingPermissions(false)
      }
    }
    loadPermissions()
  }, [])

  // Mettre à jour les permission_ids quand les permissions disponibles et le rôle sont chargés
  useEffect(() => {
    if (role && permissions.length > 0) {
      const permissionIds = extractPermissionIds(role)
      console.log('🔄 Synchronisation permissions - Rôle:', role.name)
      console.log('🔄 Permissions du rôle (raw):', JSON.stringify(role.permissions, null, 2))
      console.log('🔄 IDs extraits:', permissionIds)
      console.log('🔄 Permissions disponibles (first 3):', permissions.slice(0, 3).map(p => ({ id: p.id, code: p.code })))
      
      if (permissionIds.length > 0) {
        // Vérifier que les IDs correspondent aux permissions disponibles
        const validIds = permissionIds.filter(id => {
          const exists = permissions.some(p => p.id === id)
          if (!exists) {
            console.warn(`⚠️ Permission ID ${id} non trouvée dans les permissions disponibles`)
          }
          return exists
        })
        console.log('✅ IDs valides (matchés):', validIds.length, 'sur', permissionIds.length)
        
        if (validIds.length > 0) {
          setFormData(prev => ({
            ...prev,
            permission_ids: validIds
          }))
        } else {
          console.error('❌ Aucun ID valide trouvé. Vérifiez le format des permissions retournées par le backend.')
        }
      } else {
        console.warn('⚠️ Aucune permission trouvée dans le rôle')
      }
    }
  }, [role, permissions])

  // Grouper les permissions par catégorie
  const categories = [...new Set(permissions.map(p => p.category))].sort()

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }))
    // Effacer l'erreur pour ce champ
    if (errors[name]) {
      setErrors(prev => ({ ...prev, [name]: null }))
    }
  }

  const handleTogglePermission = (permissionId) => {
    setFormData(prev => {
      const currentIds = prev.permission_ids || []
      const newIds = currentIds.includes(permissionId)
        ? currentIds.filter(id => id !== permissionId)
        : [...currentIds, permissionId]
      return { ...prev, permission_ids: newIds }
    })
  }

  const handleToggleCategory = (category, selectAll) => {
    const categoryPermissions = permissions.filter(p => p.category === category)
    const categoryIds = categoryPermissions.map(p => p.id)
    
    setFormData(prev => {
      const currentIds = prev.permission_ids || []
      if (selectAll) {
        // Ajouter toutes les permissions de la catégorie
        const newIds = [...new Set([...currentIds, ...categoryIds])]
        return { ...prev, permission_ids: newIds }
      } else {
        // Retirer toutes les permissions de la catégorie
        const newIds = currentIds.filter(id => !categoryIds.includes(id))
        return { ...prev, permission_ids: newIds }
      }
    })
  }

  const handleSelectAll = () => {
    const allIds = permissions.map(p => p.id)
    setFormData(prev => ({ ...prev, permission_ids: allIds }))
  }

  const handleDeselectAll = () => {
    setFormData(prev => ({ ...prev, permission_ids: [] }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()

    // Validation
    const newErrors = {}
    if (!formData.name || !formData.name.trim()) {
      newErrors.name = 'Le nom du rôle est requis'
    }
    if (!formData.permission_ids || formData.permission_ids.length === 0) {
      newErrors.permissions = 'Au moins une permission est requise'
    }

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors)
      return
    }

    onSubmit(formData)
  }

  const selectedCount = formData.permission_ids?.length || 0
  const totalCount = permissions.length
  const allSelected = selectedCount === totalCount && totalCount > 0

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {/* Informations de base */}
      <div className="card-pro p-4">
        <h2 className="text-lg font-bold text-gray-900 mb-4 flex items-center">
          <ShieldCheck className="mr-2" style={{ color: '#185CD6' }} size={20} />
          Informations de base
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-semibold text-gray-700 mb-1">
              Nom du rôle *
            </label>
            <input
              type="text"
              name="name"
              value={formData.name}
              onChange={handleChange}
              placeholder="Ex: Enquêteur Principal"
              className="input-standard w-full h-btn text-sm px-3"
              required
            />
            {errors.name && (
              <p className="text-xs text-red-600 mt-1">{errors.name}</p>
            )}
          </div>
          <div className="md:col-span-2">
            <label className="block text-sm font-semibold text-gray-700 mb-1">
              Description *
            </label>
            <textarea
              name="description"
              value={formData.description}
              onChange={handleChange}
              placeholder="Décrivez les responsabilités de ce rôle..."
              rows="2"
              className="input-standard w-full text-sm px-3 py-2 min-h-[60px] max-h-[100px] resize-y"
              required
            ></textarea>
          </div>
          <div className="md:col-span-2 flex items-center space-x-2">
            <input
              type="checkbox"
              name="is_active"
              id="is_active"
              checked={formData.is_active}
              onChange={handleChange}
              className="w-4 h-4 rounded focus:ring-2"
              style={{ accentColor: '#185CD6' }}
            />
            <label htmlFor="is_active" className="text-sm font-semibold text-gray-700">
              Rôle actif
            </label>
          </div>
        </div>
      </div>

      {/* Permissions */}
      <div className="card-pro p-4">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-bold text-gray-900 flex items-center">
            <Key className="mr-2" style={{ color: '#185CD6' }} size={20} />
            <span>Permissions</span>
            <span className="ml-2 px-3 py-1 rounded-full text-sm font-semibold" 
                  style={{ backgroundColor: '#185CD61A', color: '#185CD6' }}>
              {selectedCount} {selectedCount <= 1 ? 'sélectionnée' : 'sélectionnées'}
            </span>
          </h2>
          <button
            type="button"
            onClick={allSelected ? handleDeselectAll : handleSelectAll}
            className="px-4 py-2 text-sm rounded-lg font-semibold transition-colors"
            style={{ 
              backgroundColor: allSelected ? '#f3f4f6' : '#185CD6',
              color: allSelected ? '#374151' : 'white'
            }}
            onMouseEnter={(e) => {
              if (allSelected) {
                e.currentTarget.style.backgroundColor = '#e5e7eb';
              } else {
                e.currentTarget.style.backgroundColor = '#1348A8';
              }
            }}
            onMouseLeave={(e) => {
              if (allSelected) {
                e.currentTarget.style.backgroundColor = '#f3f4f6';
              } else {
                e.currentTarget.style.backgroundColor = '#185CD6';
              }
            }}
          >
            {allSelected ? 'Tout désélectionner' : 'Tout sélectionner'}
          </button>
        </div>

        {errors.permissions && (
          <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg">
            <p className="text-sm text-red-600">{errors.permissions}</p>
          </div>
        )}

        {loadingPermissions ? (
          <div className="flex items-center justify-center py-8">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
            <span className="ml-3 text-gray-600">Chargement des permissions...</span>
          </div>
        ) : (
          <div className="space-y-4">
            {categories.map((category) => (
              <PermissionCategory
                key={category}
                category={category}
                permissions={permissions}
                selectedPermissions={formData.permission_ids || []}
                onTogglePermission={handleTogglePermission}
                onToggleCategory={handleToggleCategory}
              />
            ))}
          </div>
        )}
      </div>

      {/* Boutons d'action */}
      <div className="flex justify-end space-x-4">
        <button
          type="button"
          onClick={onCancel}
          className="px-6 py-3 bg-white border-2 border-gray-200 rounded-xl font-semibold text-gray-700 hover:border-gray-300 transition-all flex items-center space-x-2"
        >
          <X size={20} />
          <span>Annuler</span>
        </button>
        <button
          type="submit"
          disabled={loading}
          className="px-6 py-3 text-white rounded-xl font-semibold transition-all flex items-center space-x-2 shadow-lg disabled:opacity-50 disabled:cursor-not-allowed"
          style={{ background: 'linear-gradient(to right, #185CD6, #1348A8)' }}
          onMouseEnter={(e) => {
            if (!loading) {
              e.currentTarget.style.background = 'linear-gradient(to right, #1348A8, #0F3A8A)';
            }
          }}
          onMouseLeave={(e) => {
            if (!loading) {
              e.currentTarget.style.background = 'linear-gradient(to right, #185CD6, #1348A8)';
            }
          }}
        >
          <Save size={20} />
          <span>{loading ? 'Enregistrement...' : role ? 'Modifier le rôle' : 'Créer le rôle'}</span>
        </button>
      </div>
    </form>
  )
}

export default RoleForm

