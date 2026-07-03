import { memo, useState } from 'react'
import { FileText, Image as ImageIcon, File, X, ZoomIn } from 'lucide-react'

/**
 * Composant Evidence Preview standardisé SGIC
 * Supporte:
 * - Images de preuve: max-width 480px
 * - Aperçu PDF: max-height 600px
 * - Empreintes digitales: 350×450px
 * - Icônes des preuves: 32×32px
 */
const SGICEvidencePreview = ({
  src,
  alt = '',
  type = 'image', // 'image' | 'pdf' | 'fingerprint' | 'document'
  fileName,
  className = '',
  onClick,
  showModal = true,
  ...props
}) => {
  const [isModalOpen, setIsModalOpen] = useState(false)
  
  const handleClick = () => {
    if (onClick) {
      onClick()
    } else if (showModal) {
      setIsModalOpen(true)
    }
  }
  
  const handleCloseModal = (e) => {
    if (e.target === e.currentTarget) {
      setIsModalOpen(false)
    }
  }
  
  // Icône selon type de fichier
  const getIcon = () => {
    switch (type) {
      case 'pdf':
      case 'document':
        return <FileText size={32} className="sgic-icon-evidence text-blue-600" />
      case 'image':
        return <ImageIcon size={32} className="sgic-icon-evidence text-green-600" />
      case 'fingerprint':
        return <File size={32} className="sgic-icon-evidence text-purple-600" />
      default:
        return <File size={32} className="sgic-icon-evidence text-gray-600" />
    }
  }
  
  // Classes selon type
  const getClasses = () => {
    switch (type) {
      case 'image':
        return 'sgic-img-evidence cursor-pointer hover:opacity-90 transition-opacity'
      case 'pdf':
        return 'sgic-pdf-preview cursor-pointer hover:opacity-90 transition-opacity'
      case 'fingerprint':
        return 'sgic-img-fingerprint cursor-pointer hover:opacity-90 transition-opacity'
      default:
        return 'sgic-icon-evidence'
    }
  }
  
  return (
    <>
      <div 
        className={`relative ${className}`}
        onClick={handleClick}
        {...props}
      >
        {type === 'image' || type === 'fingerprint' ? (
          <>
            <img
              src={src}
              alt={alt}
              className={getClasses()}
              onError={(e) => {
                e.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23ddd" width="200" height="200"/%3E%3Ctext fill="%23999" font-family="sans-serif" font-size="20" x="50%25" y="50%25" text-anchor="middle" dy=".3em"%3EImage%3C/text%3E%3C/svg%3E'
              }}
            />
            {showModal && (
              <div className="absolute inset-0 bg-black bg-opacity-0 hover:bg-opacity-20 transition-all duration-200 flex items-center justify-center rounded-lg">
                <ZoomIn size={24} className="text-white opacity-0 hover:opacity-100 transition-opacity" />
              </div>
            )}
          </>
        ) : type === 'pdf' ? (
          <div className="sgic-pdf-preview bg-white border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
            <embed
              src={src}
              type="application/pdf"
              className="w-full"
              style={{ maxHeight: '600px' }}
            />
            {fileName && (
              <p className="mt-2 text-[14px] text-gray-600 text-center truncate">
                {fileName}
              </p>
            )}
          </div>
        ) : (
          <div className="sgic-icon-evidence flex items-center justify-center">
            {getIcon()}
            {fileName && (
              <span className="ml-2 text-[13px] text-gray-600 truncate">
                {fileName}
              </span>
            )}
          </div>
        )}
      </div>
      
      {/* Modal plein écran pour images */}
      {isModalOpen && (type === 'image' || type === 'fingerprint') && (
        <div
          className="fixed inset-0 bg-black bg-opacity-75 flex items-center justify-center z-50 p-4"
          onClick={handleCloseModal}
        >
          <div className="relative max-w-[90vw] max-h-[90vh] bg-white rounded-lg overflow-hidden">
            <button
              onClick={() => setIsModalOpen(false)}
              className="absolute top-4 right-4 z-10 bg-white rounded-full p-2 hover:bg-gray-100 transition-colors"
              aria-label="Fermer"
            >
              <X size={24} />
            </button>
            <img
              src={src}
              alt={alt}
              className="max-w-full max-h-[90vh] object-contain"
            />
          </div>
        </div>
      )}
    </>
  )
}

SGICEvidencePreview.displayName = 'SGICEvidencePreview'

export default memo(SGICEvidencePreview)

