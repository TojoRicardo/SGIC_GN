import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Upload, X, FileText, Loader2, CheckCircle2, AlertCircle, Camera } from "lucide-react";
import { createUPR } from "../../services/uprService";
import Button from "../commun/Button";
import { useNotification } from "../../context/NotificationContext";

export default function UPRForm({ uprId = null, initialData = null, onSuccess }) {
  const navigate = useNavigate();
  const notification = useNotification();
  
  const [photo, setPhoto] = useState(null);
  const [photoPreview, setPhotoPreview] = useState(initialData?.photo_face_url || null);
  const [notes, setNotes] = useState(initialData?.notes || "");
  const [loading, setLoading] = useState(false);

  const handlePhotoChange = (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    
    // Vérifier le type de fichier
    if (!file.type.startsWith('image/')) {
      notification.showError({
        title: "Format invalide",
        message: "Veuillez sélectionner une image (JPG, PNG)"
      });
      return;
    }
    
    // Vérifier la taille (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
      notification.showError({
        title: "Fichier trop volumineux",
        message: "La taille maximale est de 10MB"
      });
      return;
    }
    
    setPhoto(file);
    
    // Créer une prévisualisation
    const reader = new FileReader();
    reader.onloadend = () => {
      setPhotoPreview(reader.result);
    };
    reader.readAsDataURL(file);
  };

  const removePhoto = () => {
    setPhoto(null);
    setPhotoPreview(initialData?.photo_face_url || null);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!photo && !initialData) {
      notification.showError({
        title: "Photo requise",
        message: "Veuillez sélectionner une photo de face"
      });
      return;
    }

    setLoading(true);
    
    try {
      const formData = new FormData();
      
      // Ajouter la photo si une nouvelle est fournie
      if (photo) {
        formData.append("photo_face", photo);
      }
      
      // Ajouter les notes
      if (notes) {
        formData.append("notes", notes);
      }
      
      let result;
      if (uprId) {
        // Mise à jour
        const { updateUPR } = await import("../../services/uprService");
        result = await updateUPR(uprId, formData);
        notification.showSuccess({
          title: "UPR mis à jour",
          message: `L'UPR ${result.code_upr} a été mis à jour avec succès`
        });
      } else {
        // Création
        result = await createUPR(formData);
        notification.showSuccess({
          title: "UPR créé",
          message: `UPR ${result.code_upr} créé avec succès${result.face_embedding ? '. Embedding extrait.' : '. Aucun visage détecté.'}`
        });
      }
      
      if (onSuccess) {
        onSuccess(result);
      } else {
        // Rediriger vers la page de détails
        setTimeout(() => {
          navigate(`/upr/${result.id}`);
        }, 1500);
      }
    } catch (error) {
      console.error("Erreur:", error);
      const errorMsg = error.response?.data?.error || 
                      error.response?.data?.photo_face?.[0] ||
                      error.message || 
                      "Erreur lors de l'enregistrement de l'UPR";
      
      notification.showError({
        title: "Erreur",
        message: errorMsg
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {/* Section Photo */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2 flex items-center gap-2">
          <Camera className="w-4 h-4" />
          Photo de face <span className="text-red-500">*</span>
        </label>
        
        <div className="relative">
          {photoPreview ? (
            <div className="relative group">
              <img
                src={photoPreview}
                alt="Preview"
                className="w-full h-64 object-cover rounded-lg border-2 border-gray-200"
              />
              <button
                type="button"
                onClick={removePhoto}
                className="absolute top-2 right-2 p-2 bg-red-500 text-white rounded-full opacity-0 group-hover:opacity-100 transition-opacity"
              >
                <X className="w-4 h-4" />
              </button>
              {!initialData && (
                <div className="absolute bottom-2 left-2 bg-blue-500 text-white px-3 py-1 rounded-md text-sm font-medium">
                  Nouvelle photo
                </div>
              )}
            </div>
          ) : (
            <label className="flex flex-col items-center justify-center w-full h-64 border-2 border-dashed border-gray-300 rounded-lg cursor-pointer hover:bg-gray-50 transition-colors">
              <Upload className="w-12 h-12 text-gray-400 mb-3" />
              <span className="text-sm font-medium text-gray-700 mb-1">
                Cliquez pour sélectionner une photo
              </span>
              <span className="text-xs text-gray-500">
                JPG, PNG (max 10MB)
              </span>
              <input
                type="file"
                accept="image/*"
                onChange={handlePhotoChange}
                className="hidden"
                required={!initialData}
              />
            </label>
          )}
        </div>
        
        {!photo && !initialData && (
          <div className="mt-2 p-3 bg-yellow-50 border border-yellow-200 rounded-lg flex items-start gap-2">
            <AlertCircle className="w-5 h-5 text-yellow-600 flex-shrink-0 mt-0.5" />
            <div className="text-sm text-yellow-800">
              <strong>Important :</strong> La photo de face est obligatoire pour l'extraction biométrique (embedding ArcFace).
            </div>
          </div>
        )}
      </div>

      {/* Section Notes */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2 flex items-center gap-2">
          <FileText className="w-4 h-4" />
          Notes et observations
        </label>
        <textarea
          value={notes}
          onChange={(e) => setNotes(e.target.value)}
          placeholder="Informations complémentaires sur la découverte, l'état de la personne, le contexte, etc."
          rows={5}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
        />
        <p className="mt-1 text-xs text-gray-500">
          Optionnel - Vous pouvez ajouter des notes détaillées sur cet individu non identifié
        </p>
      </div>

      {/* Actions */}
      <div className="flex items-center justify-end gap-4 pt-4 border-t border-gray-200">
        <Button
          type="button"
          onClick={() => navigate('/upr')}
          variant="outline"
          disabled={loading}
        >
          Annuler
        </Button>
        <Button
          type="submit"
          variant="primary"
          disabled={loading || (!photo && !initialData)}
          icon={loading ? Loader2 : CheckCircle2}
        >
          {loading 
            ? (uprId ? "Mise à jour..." : "Enregistrement...") 
            : (uprId ? "Mettre à jour" : "Enregistrer l'UPR")
          }
        </Button>
      </div>
    </form>
  );
}

