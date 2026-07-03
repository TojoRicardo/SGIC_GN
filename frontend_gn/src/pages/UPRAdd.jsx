import { useState, useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { ArrowLeft, Upload, X, FileText, Camera, Fingerprint, Loader2, CheckCircle2, AlertCircle, Eye, ExternalLink, Search } from "lucide-react";
import api from "../services/api";
import { searchUPRByPhoto } from "../services/uprService";
import Button from "../components/commun/Button";
import { useNotification } from "../context/NotificationContext";

export default function UPRAdd() {
  const navigate = useNavigate();
  const notification = useNotification();
  
  const [photo, setPhoto] = useState(null);
  const [empreinte, setEmpreinte] = useState(null);
  const [notes, setNotes] = useState("");
  const [loading, setLoading] = useState(false);
  const [photoPreview, setPhotoPreview] = useState(null);
  const [empreintePreview, setEmpreintePreview] = useState(null);
  const [searching, setSearching] = useState(false);
  const [searchResults, setSearchResults] = useState(null);
  const [scanCompleted, setScanCompleted] = useState(false);
  const [landmarks, setLandmarks] = useState(null);
  const [confidence, setConfidence] = useState(null);
  const canvasRef = useRef(null);
  const imageRef = useRef(null);

  const handleFileChange = (file, type = 'photo') => {
    if (!file) return;
    
    // Vérifier que c'est bien une image
    if (!file.type.startsWith('image/')) {
      notification.showError({
        title: "Format invalide",
        message: "Veuillez sélectionner un fichier image (JPG, PNG)"
      });
      return;
    }
    
    const reader = new FileReader();
    reader.onloadend = () => {
      if (type === 'photo') {
        setPhoto(file);
        setPhotoPreview(reader.result);
      } else if (type === 'empreinte') {
        setEmpreinte(file);
        setEmpreintePreview(reader.result);
      }
    };
    reader.readAsDataURL(file);
  };

  const removeImage = (type = 'photo') => {
    if (type === 'photo') {
      setPhoto(null);
      setPhotoPreview(null);
      setSearchResults(null); // Réinitialiser les résultats si la photo change
      setScanCompleted(false);
      setLandmarks(null); // Réinitialiser les landmarks
      setConfidence(null); // Réinitialiser la confiance
    } else if (type === 'empreinte') {
      setEmpreinte(null);
      setEmpreintePreview(null);
    }
  };

  // Fonction pour dessiner les landmarks sur le canvas
  useEffect(() => {
    if (!landmarks || !photoPreview || !canvasRef.current || !imageRef.current) {
      return;
    }

    const canvas = canvasRef.current;
    const img = imageRef.current;
    
    // Attendre que l'image soit chargée
    const drawLandmarks = () => {
      if (!img.complete) {
        img.onload = drawLandmarks;
        return;
      }

      // Utiliser requestAnimationFrame pour s'assurer que le DOM est mis à jour
      requestAnimationFrame(() => {
        const rect = img.getBoundingClientRect();
        const imgWidth = img.naturalWidth || img.width;
        const imgHeight = img.naturalHeight || img.height;
        const displayWidth = rect.width;
        const displayHeight = rect.height;
        
        // Ajuster le canvas à la taille de l'image affichée
        canvas.width = displayWidth;
        canvas.height = displayHeight;
        
        const ctx = canvas.getContext('2d');
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        // Calculer les ratios de mise à l'échelle
        const scaleX = displayWidth / imgWidth;
        const scaleY = displayHeight / imgHeight;
        
        // Dessiner les landmarks (points bleus)
        ctx.fillStyle = '#3B82F6'; // Bleu
        ctx.strokeStyle = '#1E40AF'; // Bleu foncé pour le contour
        ctx.lineWidth = 1;
        
        landmarks.forEach((point) => {
          if (Array.isArray(point) && point.length >= 2) {
            const x = point[0] * scaleX;
            const y = point[1] * scaleY;
            
            // Dessiner un cercle pour chaque point (plus visible)
            ctx.beginPath();
            ctx.arc(x, y, 4, 0, 2 * Math.PI);
            ctx.fill();
            
            // Contour pour meilleure visibilité
            ctx.beginPath();
            ctx.arc(x, y, 4, 0, 2 * Math.PI);
            ctx.stroke();
          }
        });
      });
    };

    // Attendre un peu pour que l'image soit rendue
    const timer = setTimeout(drawLandmarks, 100);
    
    // Gérer le redimensionnement de la fenêtre
    const handleResize = () => {
      clearTimeout(timer);
      setTimeout(drawLandmarks, 100);
    };
    
    window.addEventListener('resize', handleResize);
    
    return () => {
      clearTimeout(timer);
      window.removeEventListener('resize', handleResize);
    };
  }, [landmarks, photoPreview]);

  // Fonction pour scanner/rechercher dans la base de données (séparée de l'enregistrement)
  const handleScan = async () => {
    if (!photo) {
      notification.showError({
        title: "Photo requise",
        message: "Veuillez d'abord sélectionner une photo de face pour scanner"
      });
      return;
    }

    setSearching(true);
    setSearchResults(null);
    setScanCompleted(false);

    try {
      notification.showInfo({
        title: "🔍 Recherche en cours...",
        message: "Scan du visage et recherche dans la base de données..."
      });

      const results = await searchUPRByPhoto(photo, 0.35, 5);
      
      // Vérifier s'il y a des correspondances strictes (distance < 0.90 pour ArcFace)
      const strictMatches = results.upr_matches?.filter(m => m.is_strict_match) || [];
      const strictCriminelMatches = results.criminel_matches?.filter(m => m.is_strict_match) || [];
      
      setSearchResults({
        strictMatches,
        strictCriminelMatches,
        allMatches: results.upr_matches || [],
        allCriminelMatches: results.criminel_matches || [],
        totalMatches: results.total_matches || 0
      });
      
      // Stocker les landmarks et la confiance pour l'affichage
      if (results.landmarks) {
        setLandmarks(results.landmarks);
      }
      if (results.confidence !== null && results.confidence !== undefined) {
        setConfidence(results.confidence);
      }
      
      setScanCompleted(true);

      if (strictMatches.length > 0 || strictCriminelMatches.length > 0) {
        // Personne trouvée dans la base de données
        const bestMatch = strictMatches[0] || strictCriminelMatches[0];
        
        if (bestMatch.type === 'UPR') {
          notification.showWarning({
            title: "⚠️ Personne déjà enregistrée",
            message: `Cette personne existe déjà dans la base de données. UPR: ${bestMatch.code_upr}`
          });
        } else {
          notification.showWarning({
            title: "⚠️ Criminel identifié",
            message: `Cette personne correspond à un criminel déjà enregistré: ${bestMatch.numero_fiche}`
          });
        }
      } else {
        // Aucune correspondance stricte trouvée
        notification.showSuccess({
          title: "✅ Nouvelle personne",
          message: "Aucune correspondance trouvée dans la base de données. Vous pouvez maintenant enregistrer cette UPR."
        });
      }
      
    } catch (searchError) {
      console.error("Erreur lors de la recherche:", searchError);
      notification.showError({
        title: "Erreur de recherche",
        message: "Impossible d'effectuer la recherche. Vérifiez votre connexion et réessayez."
      });
      setSearchResults(null);
      setScanCompleted(false);
    } finally {
      setSearching(false);
    }
  };

  // Fonction pour enregistrer l'UPR (appelée APRÈS le scan)
  const submit = async () => {
    if (!photo) {
      notification.showError({
        title: "Photo requise",
        message: "Veuillez sélectionner une photo de face (obligatoire)"
      });
      return;
    }

    // Vérifier si un scan a été effectué et si une correspondance stricte existe
    if (searchResults && (searchResults.strictMatches.length > 0 || searchResults.strictCriminelMatches.length > 0)) {
      const bestMatch = searchResults.strictMatches[0] || searchResults.strictCriminelMatches[0];
      
      // Demander confirmation avant de rediriger
      const confirmRedirect = window.confirm(
        `Cette personne existe déjà dans la base de données.\n\n` +
        `${bestMatch.type === 'UPR' ? `UPR: ${bestMatch.code_upr}` : `Criminel: ${bestMatch.numero_fiche}`}\n\n` +
        `Voulez-vous voir le fichier existant ?`
      );
      
      if (confirmRedirect) {
        if (bestMatch.type === 'UPR') {
          navigate(`/upr/${bestMatch.id}`);
        } else {
          navigate(`/criminels/${bestMatch.id}`);
        }
      }
      
      return; // Ne pas enregistrer
    }

    // Si pas de scan effectué, demander à l'utilisateur de scanner d'abord
    if (!scanCompleted) {
      notification.showWarning({
        title: "Scan requis",
        message: "Veuillez d'abord scanner le visage pour vérifier si la personne existe déjà dans la base de données"
      });
      return;
    }

    // Enregistrer l'UPR (seulement si aucun doublon strict trouvé)
    setLoading(true);
    const form = new FormData();
    form.append("profil_face", photo, photo.name || "photo.jpg");
    if (empreinte) form.append("empreinte_digitale", empreinte, empreinte.name || "empreinte.jpg");
    if (notes) form.append("notes", notes);

    // Vérifier le contenu du FormData
    console.log('FormData créé:', {
      hasPhoto: form.has('profil_face'),
      photoName: photo?.name,
      photoSize: photo?.size,
      photoType: photo?.type
    });

    try {
      // Ne pas définir Content-Type manuellement - Axios le fera automatiquement pour FormData
      const res = await api.post('/upr/', form);
      
      // Note: La vérification de doublon est déjà faite avant l'enregistrement
      // via la recherche automatique (searchUPRByPhoto) dans la fonction submit()
      
      // Vérifier s'il y a des doublons détectés
      if (res.data.duplicate_warning) {
        const warning = res.data.duplicate_warning;
        const details = warning.details?.join('\n') || '';
        
        notification.showWarning({
          title: "⚠️ Doublon détecté !",
          message: `${warning.message}\n\n${details}\n\nL'UPR a été créé, mais cette personne existe déjà dans la base de données.`
        });
        
        // Afficher aussi dans la console pour le débogage
        console.warn('Doublon détecté:', {
          count: warning.count,
          details: warning.details,
          matches: res.data.matches
        });
      } else if (res.data.matches && res.data.matches.total_matches > 0) {
        // Correspondances faibles détectées
        notification.showInfo({
          title: "Correspondances trouvées",
          message: `${res.data.matches.total_matches} correspondance(s) possible(s) détectée(s). Vérifiez les correspondances dans les détails de l'UPR.`
        });
      } else {
        // Pas de correspondances
        notification.showSuccess({
          title: "UPR créé avec succès",
          message: `Code UPR: ${res.data.code_upr}`
        });
      }
      
      setTimeout(() => {
        navigate(`/upr/${res.data.id}`);
      }, 1500);
    } catch (err) {
      console.error("Erreur:", err);
      const errorMsg = err.response?.data?.error || err.response?.data?.profil_face?.[0] || err.message || "Erreur lors de la création de l'UPR";
      notification.showError({
        title: "Erreur",
        message: errorMsg
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 p-4 md:p-6">
      <div className="max-w-5xl mx-auto">
        {/* Header amélioré */}
        <div className="mb-8 bg-white rounded-xl shadow-lg border border-gray-200 p-6">
          <div className="flex items-center gap-4">
            <button
              onClick={() => navigate('/upr')}
              className="p-2.5 hover:bg-blue-50 rounded-lg transition-all duration-200 hover:scale-105 text-gray-600 hover:text-blue-600"
              title="Retour à la liste"
            >
              <ArrowLeft className="w-5 h-5" />
            </button>
            <div>
              <h1 className="text-3xl md:text-4xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                Ajouter un UPR
              </h1>
              <p className="text-gray-600 mt-1 font-medium">Enregistrer un individu non identifié</p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-xl shadow-lg border border-gray-200 overflow-hidden">
          {/* Photos Section - Côte à côte */}
          <div className="mb-8 p-6">
            <div className="bg-gradient-to-r from-blue-50 to-indigo-50 rounded-lg p-4 mb-6 border border-blue-100">
              <h2 className="text-xl font-bold text-gray-900 mb-2 flex items-center gap-2">
                <Camera className="w-5 h-5 text-blue-600" />
                Données biométriques
              </h2>
              <p className="text-sm text-gray-600">Téléchargez les photos et empreintes pour l'extraction automatique des données biométriques</p>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Photo de face */}
              <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-xl p-5 border-2 border-blue-200">
                <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
                  <div className="p-2 bg-blue-100 rounded-lg">
                    <Camera className="w-5 h-5 text-blue-600" />
                  </div>
                  Photo de face 
                  <span className="ml-2 px-2 py-1 bg-red-100 text-red-700 rounded text-xs font-semibold">*</span>
                </h3>
                <div className="relative">
                  {photoPreview ? (
                    <div className="relative group">
                      <div className="relative w-full h-80">
                        <img
                          ref={imageRef}
                          src={photoPreview}
                          alt="Photo preview"
                          className="w-full h-80 object-cover rounded-lg border-2 border-blue-300 shadow-lg transition-transform duration-300 group-hover:scale-[1.02]"
                        />
                        {/* Canvas overlay pour les landmarks */}
                        {landmarks && (
                          <canvas
                            ref={canvasRef}
                            className="absolute top-0 left-0 w-full h-80 rounded-lg pointer-events-none"
                            style={{ zIndex: 10 }}
                          />
                        )}
                        {/* Badge de confiance */}
                        {confidence !== null && confidence !== undefined && (
                          <div className="absolute top-3 left-3 bg-green-500 text-white px-3 py-1.5 rounded-lg text-xs font-semibold shadow-md flex items-center gap-2 z-20">
                            <CheckCircle2 className="w-4 h-4" />
                            Confiance: {(confidence * 100).toFixed(1)}%
                          </div>
                        )}
                        {/* Badge photo sélectionnée (si pas de confiance) */}
                        {confidence === null && (
                          <div className="absolute bottom-3 left-3 bg-green-500 text-white px-3 py-1.5 rounded-lg text-xs font-semibold shadow-md">
                            ✓ Photo sélectionnée
                          </div>
                        )}
                        <button
                          onClick={() => removeImage('photo')}
                          className="absolute top-3 right-3 p-2.5 bg-red-500 text-white rounded-full opacity-0 group-hover:opacity-100 transition-all duration-200 hover:bg-red-600 hover:scale-110 shadow-lg z-30"
                          title="Supprimer la photo"
                        >
                          <X className="w-5 h-5" />
                        </button>
                      </div>
                    </div>
                  ) : (
                    <label className="flex flex-col items-center justify-center w-full h-80 border-2 border-dashed border-blue-300 rounded-lg cursor-pointer hover:bg-blue-50 transition-all duration-200 hover:border-blue-400 bg-white">
                      <div className="p-4 bg-blue-100 rounded-full mb-4">
                        <Upload className="w-12 h-12 text-blue-600" />
                      </div>
                      <span className="text-base font-semibold text-gray-800 mb-2">Cliquez pour sélectionner</span>
                      <span className="text-sm text-gray-600 mb-1">ou glissez-déposez l'image</span>
                      <span className="text-xs text-gray-500">JPG, PNG (max 10MB)</span>
                      <input
                        type="file"
                        accept="image/jpeg,image/jpg,image/png"
                        onChange={(e) => handleFileChange(e.target.files[0], 'photo')}
                        className="hidden"
                      />
                    </label>
                  )}
                </div>
                <p className="text-xs text-gray-600 mt-3 text-center font-medium">
                  <span className="text-red-500 font-bold">*</span> Obligatoire pour l'extraction biométrique (embedding ArcFace)
                </p>
              </div>

              {/* Empreinte digitale */}
              <div className="bg-gradient-to-br from-cyan-50 to-blue-50 rounded-xl p-5 border-2 border-cyan-200">
                <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
                  <div className="p-2 bg-cyan-100 rounded-lg">
                    <Fingerprint className="w-5 h-5 text-cyan-600" />
                  </div>
                  Empreinte digitale
                  <span className="ml-2 px-2 py-1 bg-gray-100 text-gray-600 rounded text-xs font-semibold">Optionnel</span>
                </h3>
                <div className="relative">
                  {empreintePreview ? (
                    <div className="relative group">
                      <img
                        src={empreintePreview}
                        alt="Empreinte preview"
                        className="w-full h-80 object-contain bg-white rounded-lg border-2 border-cyan-300 shadow-lg transition-transform duration-300 group-hover:scale-[1.02]"
                      />
                      <button
                        onClick={() => removeImage('empreinte')}
                        className="absolute top-3 right-3 p-2.5 bg-red-500 text-white rounded-full opacity-0 group-hover:opacity-100 transition-all duration-200 hover:bg-red-600 hover:scale-110 shadow-lg"
                        title="Supprimer l'empreinte"
                      >
                        <X className="w-5 h-5" />
                      </button>
                      <div className="absolute bottom-3 left-3 bg-green-500 text-white px-3 py-1.5 rounded-lg text-xs font-semibold shadow-md">
                        ✓ Empreinte sélectionnée
                      </div>
                    </div>
                  ) : (
                    <label className="flex flex-col items-center justify-center w-full h-80 border-2 border-dashed border-cyan-300 rounded-lg cursor-pointer hover:bg-cyan-50 transition-all duration-200 hover:border-cyan-400 bg-white">
                      <div className="p-4 bg-cyan-100 rounded-full mb-4">
                        <Fingerprint className="w-12 h-12 text-cyan-600" />
                      </div>
                      <span className="text-base font-semibold text-gray-800 mb-2">Cliquez pour sélectionner</span>
                      <span className="text-sm text-gray-600 mb-1">ou glissez-déposez l'image</span>
                      <span className="text-xs text-gray-500">JPG, PNG (Optionnel)</span>
                      <input
                        type="file"
                        accept="image/jpeg,image/jpg,image/png"
                        onChange={(e) => handleFileChange(e.target.files[0], 'empreinte')}
                        className="hidden"
                      />
                    </label>
                  )}
                </div>
                <p className="text-xs text-gray-600 mt-3 text-center font-medium">
                  Optionnelle pour la reconnaissance dactyloscopique
                </p>
              </div>
            </div>
          </div>

          {/* Informations Section */}
          <div className="p-6 space-y-6 border-t border-gray-200">
            <div className="bg-gradient-to-r from-amber-50 to-orange-50 rounded-lg p-4 border border-amber-100">
              <h2 className="text-xl font-bold text-gray-900 mb-2 flex items-center gap-2">
                <FileText className="w-5 h-5 text-amber-600" />
                Informations complémentaires
              </h2>
              <p className="text-sm text-gray-600">Ajoutez des notes et observations sur cet individu non identifié</p>
            </div>

            {/* Notes */}
            <div>
              <label className="block text-sm font-semibold text-gray-800 mb-3 flex items-center gap-2">
                <FileText className="w-4 h-4 text-amber-600" />
                Notes et observations
              </label>
              <textarea
                value={notes}
                onChange={(e) => setNotes(e.target.value)}
                placeholder="Informations complémentaires sur la découverte, l'état de la personne, le contexte, etc."
                rows={6}
                className="w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 resize-none transition-all duration-200 bg-white shadow-sm"
              />
              <p className="text-xs text-gray-500 mt-2 flex items-center gap-1">
                <span className="text-gray-400">💡</span>
                Ces informations seront enregistrées avec l'UPR et pourront être consultées ultérieurement
              </p>
            </div>
          </div>

          {/* Résultats du scan */}
          {searchResults && scanCompleted && (
            <div className="p-6 border-t border-gray-200 bg-gray-50">
              <div className="mb-4">
                <h3 className="text-lg font-bold text-gray-900 mb-2 flex items-center gap-2">
                  <Search className="w-5 h-5 text-blue-600" />
                  Résultats du scan
                </h3>
              </div>
              
              {searchResults.strictMatches.length > 0 || searchResults.strictCriminelMatches.length > 0 ? (
                <div className="space-y-4">
                  {searchResults.strictMatches.map((match, index) => (
                    <div key={index} className="bg-amber-50 border-2 border-amber-300 rounded-lg p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="font-semibold text-amber-900">⚠️ UPR existant trouvé</p>
                          <p className="text-sm text-amber-800 mt-1">
                            Code: {match.code_upr} - {match.nom_temporaire}
                          </p>
                          <p className="text-xs text-amber-700 mt-1">
                            Distance: {match.distance.toFixed(4)} (correspondance stricte)
                          </p>
                        </div>
                        <Button
                          onClick={() => navigate(`/upr/${match.id}`)}
                          variant="primary"
                          icon={Eye}
                          className="bg-amber-600 hover:bg-amber-700"
                        >
                          Voir l'UPR
                        </Button>
                      </div>
                    </div>
                  ))}
                  
                  {searchResults.strictCriminelMatches.map((match, index) => (
                    <div key={index} className="bg-red-50 border-2 border-red-300 rounded-lg p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="font-semibold text-red-900">⚠️ Criminel identifié</p>
                          <p className="text-sm text-red-800 mt-1">
                            {match.numero_fiche} - {match.nom} {match.prenom}
                          </p>
                          <p className="text-xs text-red-700 mt-1">
                            Distance: {match.distance.toFixed(4)} (correspondance stricte)
                          </p>
                        </div>
                        <Button
                          onClick={() => navigate(`/criminels/${match.id}`)}
                          variant="primary"
                          icon={Eye}
                          className="bg-red-600 hover:bg-red-700"
                        >
                          Voir la fiche
                        </Button>
                      </div>
                    </div>
                  ))}
                  
                  <div className="bg-yellow-100 border border-yellow-400 rounded-lg p-3">
                    <p className="text-sm text-yellow-800 font-semibold">
                      ⚠️ Cette personne existe déjà. L'enregistrement ne sera pas effectué.
                    </p>
                  </div>
                </div>
              ) : (
                <div className="bg-green-50 border-2 border-green-300 rounded-lg p-4">
                  <div className="flex items-center gap-3">
                    <CheckCircle2 className="w-6 h-6 text-green-600" />
                    <div>
                      <p className="font-semibold text-green-900">✅ Aucune correspondance trouvée</p>
                      <p className="text-sm text-green-800 mt-1">
                        Cette personne n'existe pas encore dans la base de données. Vous pouvez procéder à l'enregistrement.
                      </p>
                    </div>
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Actions */}
          <div className="p-6 bg-gradient-to-r from-gray-50 to-gray-100 border-t-2 border-gray-200 space-y-4">
            {/* Bouton Scanner (séparé) */}
            <div className="flex items-center justify-between gap-4">
              <Button
                onClick={() => navigate('/upr')}
                variant="outline"
                disabled={loading || searching}
                className="w-full sm:w-auto"
              >
                Annuler
              </Button>
              
              <Button
                onClick={handleScan}
                variant="secondary"
                disabled={loading || searching || !photo}
                icon={searching ? Loader2 : Search}
                className="w-full sm:w-auto bg-blue-500 hover:bg-blue-600 text-white"
              >
                {searching ? (
                  <span className="flex items-center gap-2">
                    <Loader2 className="w-4 h-4 animate-spin" />
                    Scan en cours...
                  </span>
                ) : (
                  <span className="flex items-center gap-2">
                    <Search className="w-4 h-4" />
                    Scanner le visage
                  </span>
                )}
              </Button>
            </div>

            {/* Bouton Enregistrer (séparé) */}
            <div className="flex justify-end">
              <Button
                onClick={submit}
                variant="primary"
                disabled={loading || searching || !photo || !scanCompleted || (searchResults && (searchResults.strictMatches.length > 0 || searchResults.strictCriminelMatches.length > 0))}
                icon={loading ? Loader2 : CheckCircle2}
                className="w-full sm:w-auto bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 shadow-lg hover:shadow-xl transition-all duration-200"
              >
                {loading ? (
                  <span className="flex items-center gap-2">
                    <Loader2 className="w-4 h-4 animate-spin" />
                    Enregistrement en cours...
                  </span>
                ) : (
                  <span className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4" />
                    Enregistrer l'UPR
                  </span>
                )}
              </Button>
            </div>
          </div>


          {/* Info Box */}
          {!photo && (
            <div className="mx-6 mb-6 p-5 bg-gradient-to-r from-yellow-50 to-amber-50 border-2 border-yellow-300 rounded-xl flex items-start gap-4 shadow-md">
              <div className="p-2 bg-yellow-100 rounded-lg">
                <AlertCircle className="w-6 h-6 text-yellow-600 flex-shrink-0" />
              </div>
              <div className="flex-1">
                <h4 className="text-sm font-bold text-yellow-900 mb-1">Note importante</h4>
                <p className="text-sm text-yellow-800 leading-relaxed">
                  La photo de face est <strong>obligatoire</strong> pour l'extraction biométrique (embedding ArcFace) et la reconnaissance faciale. 
                  Sans cette photo, l'UPR ne pourra pas être utilisé pour les recherches de correspondances.
                </p>
              </div>
            </div>
          )}

          {/* Info Box - Instructions */}
          {photo && !scanCompleted && (
            <div className="mx-6 mb-6 p-5 bg-gradient-to-r from-blue-50 to-indigo-50 border-2 border-blue-300 rounded-xl flex items-start gap-4 shadow-md">
              <div className="p-2 bg-blue-100 rounded-lg">
                <Search className="w-6 h-6 text-blue-600 flex-shrink-0" />
              </div>
              <div className="flex-1">
                <h4 className="text-sm font-bold text-blue-900 mb-1">Étape 1 : Scanner le visage</h4>
                <p className="text-sm text-blue-800 leading-relaxed">
                  Avant d'enregistrer, <strong>cliquez sur "Scanner le visage"</strong> pour rechercher si cette personne existe déjà dans la base de données. 
                  L'enregistrement ne sera possible qu'après avoir effectué le scan.
                </p>
              </div>
            </div>
          )}

          {scanCompleted && searchResults && (searchResults.strictMatches.length === 0 && searchResults.strictCriminelMatches.length === 0) && (
            <div className="mx-6 mb-6 p-5 bg-gradient-to-r from-green-50 to-emerald-50 border-2 border-green-300 rounded-xl flex items-start gap-4 shadow-md">
              <div className="p-2 bg-green-100 rounded-lg">
                <CheckCircle2 className="w-6 h-6 text-green-600 flex-shrink-0" />
              </div>
              <div className="flex-1">
                <h4 className="text-sm font-bold text-green-900 mb-1">✅ Scan terminé</h4>
                <p className="text-sm text-green-800 leading-relaxed">
                  Aucune correspondance trouvée. Vous pouvez maintenant <strong>cliquer sur "Enregistrer l'UPR"</strong> pour créer une nouvelle entrée.
                </p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
