import React, { useEffect, useMemo, useState, useCallback } from 'react'
import { Plus, Pencil, Trash2, Loader2 } from 'lucide-react'

import {
  fetchAssignations,
  createAssignation,
  updateAssignation,
  deleteAssignation,
  fetchDossiers,
  fetchEnqueteurs,
} from '../../services/assignationEnqueteService'
import { useAuth } from '../../context/AuthContext'
import { useToast } from '../../context/ToastContext'
import AssignationForm from './AssignationForm'

const ETATS = [
  { value: 'en_attente', label: 'En attente' },
  { value: 'en_cours', label: 'En cours' },
  { value: 'cloturee', label: 'Clôturée' },
]

const initialForm = {
  id: null,
  dossier: '',
  enqueteur: '',
  etat_enquete: 'en_attente',
  commentaire: '',
}

const AssignationsList = () => {
  const { utilisateur } = useAuth()
  const { showSuccess, showError } = useToast()
  const [assignations, setAssignations] = useState([])
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')
  const [isModalOpen, setIsModalOpen] = useState(false)
  const [formData, setFormData] = useState(initialForm)
  const [dossiers, setDossiers] = useState([])
  const [enqueteurs, setEnqueteurs] = useState([])

  const role = (utilisateur?.role || '').toLowerCase()
  const isAdmin = utilisateur?.is_staff || role.startsWith('administrateur')

  const loadAssignations = useCallback(async () => {
    try {
      setLoading(true)
      setError('')
      const data = await fetchAssignations()
      setAssignations(Array.isArray(data) ? data : data.results || [])
    } catch (err) {
      console.error('Erreur chargement assignations:', err)
      setError("Impossible de charger les assignations. Veuillez réessayer.")
      showError("Impossible de charger les assignations.")
    } finally {
      setLoading(false)
    }
  }, [showError])

  const loadOptions = useCallback(async () => {
    try {
      const [dossiersData, enqueteursData] = await Promise.all([
        fetchDossiers(),
        fetchEnqueteurs(),
      ])

      setDossiers(dossiersData || [])
      setEnqueteurs(enqueteursData || [])
    } catch (err) {
      console.error('Erreur chargement options:', err)
      showError("Impossible de charger la liste des dossiers ou des enquêteurs.")
    }
  }, [showError])

  useEffect(() => {
    loadAssignations()
    if (isAdmin) {
      loadOptions()
    }
  }, [isAdmin, loadAssignations, loadOptions])

  const handleOpenModal = (assignation = null) => {
    if (!isAdmin) return

    if (!dossiers.length || !enqueteurs.length) {
      loadOptions()
    }

    if (assignation) {
      setFormData({
        id: assignation.id,
        dossier: assignation.dossier,
        enqueteur: assignation.enqueteur,
        etat_enquete: assignation.etat_enquete,
        commentaire: assignation.commentaire || '',
      })
    } else {
      setFormData(initialForm)
    }
    setIsModalOpen(true)
  }

  const handleCloseModal = () => {
    if (saving) return
    setIsModalOpen(false)
    setFormData(initialForm)
  }

  const handleChange = (event) => {
    const { name, value } = event.target
    setFormData((prev) => ({ ...prev, [name]: value }))
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    if (!isAdmin) return

    if (!formData.dossier || !formData.enqueteur) {
      showError('Veuillez sélectionner un dossier et un enquêteur.')
      return
    }

    try {
      setSaving(true)
      const payload = {
        dossier: formData.dossier,
        enqueteur: formData.enqueteur,
        etat_enquete: formData.etat_enquete,
        commentaire: formData.commentaire,
      }

      if (formData.id) {
        await updateAssignation(formData.id, payload)
        showSuccess("Assignation mise à jour avec succès.")
      } else {
        await createAssignation(payload)
        showSuccess("Assignation créée avec succès.")
      }

      handleCloseModal()
      loadAssignations()
    } catch (err) {
      console.error('Erreur sauvegarde assignation:', err)
      const message = err.response?.data?.detail || err.response?.data?.message || 'Opération impossible.'
      showError(message)
    } finally {
      setSaving(false)
    }
  }

  const handleDelete = async (assignation) => {
    if (!isAdmin) return
    const confirmation = window.confirm(
      `Supprimer l'assignation de ${assignation.enqueteur_detail?.username || 'cet enquêteur'} ?`
    )
    if (!confirmation) return

    try {
      await deleteAssignation(assignation.id)
      showSuccess("Assignation supprimée.")
      loadAssignations()
    } catch (err) {
      console.error('Erreur suppression assignation:', err)
      showError("Impossible de supprimer cette assignation.")
    }
  }

  const formatDate = (isoDate) => {
    try {
      return new Date(isoDate).toLocaleString('fr-FR', {
        day: '2-digit',
        month: 'short',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
      })
    } catch {
      return isoDate
    }
  }

  const etatLabel = (value) =>
    ETATS.find((option) => option.value === value)?.label || value

  const dossierOptions = useMemo(() => {
    return dossiers.map((item) => ({
      value: item.id,
      label: `${item.numero_fiche || 'Fiche'} • ${item.nom || ''} ${item.prenom || ''}`.trim(),
    }))
  }, [dossiers])

  const enqueteurOptions = useMemo(() => {
    return enqueteurs.map((user) => ({
      value: user.id,
      label: `${user.username} ${user.last_name ? `(${user.last_name})` : ''}`,
    }))
  }, [enqueteurs])

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-gray-900">Assignations d&apos;enquête</h1>
          <p className="text-sm text-gray-500">
            Suivez les enquêtes attribuées aux enquêteurs et gérez leur progression.
          </p>
        </div>
        {isAdmin && (
          <button
            type="button"
            onClick={() => handleOpenModal()}
            className="inline-flex items-center gap-2 rounded-lg bg-indigo-600 px-4 py-2 text-sm font-medium text-white shadow-sm transition hover:bg-indigo-500 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2"
          >
            <Plus className="h-4 w-4" />
            Nouvelle assignation
          </button>
        )}
      </div>

      <div className="rounded-xl border border-gray-200 bg-white shadow-sm">
        {loading ? (
          <div className="flex items-center justify-center py-16">
            <Loader2 className="h-6 w-6 animate-spin text-indigo-600" />
            <span className="ml-3 text-sm text-gray-500">Chargement des assignations...</span>
          </div>
        ) : error ? (
          <div className="p-6 text-center text-sm text-red-600">{error}</div>
        ) : assignations.length === 0 ? (
          <div className="p-10 text-center text-sm text-gray-500">
            Aucune assignation enregistrée pour le moment.
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
                    Dossier
                  </th>
                  <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
                    Enquêteur
                  </th>
                  <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
                    Date
                  </th>
                  <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
                    État
                  </th>
                  <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
                    Commentaire
                  </th>
                  {isAdmin && (
                    <th className="px-4 py-3 text-right text-xs font-medium uppercase tracking-wider text-gray-500">
                      Actions
                    </th>
                  )}
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200 bg-white">
                {assignations.map((assignation) => (
                  <tr key={assignation.id} className="hover:bg-gray-50">
                    <td className="px-4 py-3 text-sm text-gray-700">
                      {assignation?.dossier_detail?.titre ||
                        assignation?.dossier_detail?.numero_fiche ||
                        `Dossier #${assignation.dossier}`}
                    </td>
                    <td className="px-4 py-3 text-sm text-gray-700">
                      {assignation?.enqueteur_detail?.username || `Utilisateur #${assignation.enqueteur}`}
                    </td>
                    <td className="px-4 py-3 text-sm text-gray-500">
                      {formatDate(assignation.date_assignation)}
                    </td>
                    <td className="px-4 py-3 text-sm">
                      <span
                        className={`
                          inline-flex items-center rounded-full px-2.5 py-1 text-xs font-medium
                          ${
                            assignation.etat_enquete === 'cloturee'
                              ? 'bg-emerald-100 text-emerald-700'
                              : assignation.etat_enquete === 'en_cours'
                                ? 'bg-blue-100 text-blue-700'
                                : 'bg-amber-100 text-amber-700'
                          }
                        `}
                      >
                        {etatLabel(assignation.etat_enquete)}
                      </span>
                    </td>
                    <td className="max-w-xs px-4 py-3 text-sm text-gray-600">
                      <p className="truncate" title={assignation.commentaire || '—'}>
                        {assignation.commentaire || '—'}
                      </p>
                    </td>
                    {isAdmin && (
                      <td className="px-4 py-3 text-right">
                        <div className="flex justify-end gap-2">
                          <button
                            type="button"
                            onClick={() => handleOpenModal(assignation)}
                            className="inline-flex items-center rounded-lg border border-gray-200 bg-white px-3 py-1.5 text-sm text-gray-700 shadow-sm transition hover:border-gray-300 hover:bg-gray-50"
                          >
                            <Pencil className="mr-1.5 h-4 w-4" />
                            Modifier
                          </button>
                          <button
                            type="button"
                            onClick={() => handleDelete(assignation)}
                            className="inline-flex items-center rounded-lg border border-red-200 bg-white px-3 py-1.5 text-sm text-red-600 shadow-sm transition hover:border-red-300 hover:bg-red-50"
                          >
                            <Trash2 className="mr-1.5 h-4 w-4" />
                            Supprimer
                          </button>
                        </div>
                      </td>
                    )}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      <AssignationForm
        isOpen={isModalOpen}
        onClose={handleCloseModal}
        onSubmit={handleSubmit}
        onChange={handleChange}
        formData={formData}
        dossiers={dossierOptions}
        enqueteurs={enqueteurOptions}
        etats={ETATS}
        saving={saving}
      />
    </div>
  )
}

export default AssignationsList

