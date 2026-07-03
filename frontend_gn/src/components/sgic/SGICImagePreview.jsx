import { memo, useState } from 'react'
import { X, ZoomIn } from 'lucide-react'

/**
 * Composant Image Preview standardisé SGIC
 * Supporte:
 * - Images profil criminel: 350×450px (face, profil gauche, profil droit)
 * - Miniatures liste: 96×96px
 * - Images preuves: max-width 480px
 * - Empreintes digitales: 350×450px
 */
const SGICImagePreview = ({
  src,
  alt = '',
  type = 'profile', // 'profile' | 'thumb' | 'evidence' | 'fingerprint'
  className = '',
  onClick,
  showModal = true,
  ...props
}) => {
  const [isModalOpen, setIsModalOpen] = useState(false)
  
  const typeClasses = {
    profile: 'sgic-img-criminal-profile',
    thumb: 'sgic-img-criminal-thumb',
    evidence: 'sgic-img-evidence',
    fingerprint: 'sgic-img-fingerprint',
  }
  
  const handleClick = () => {
    if (onClick) {
      onClick()
    } else if (showModal && type !== 'thumb') {
      setIsModalOpen(true)
    }
  }
  
  const handleCloseModal = (e) => {
    if (e.target === e.currentTarget) {
      setIsModalOpen(false)
    }
  }
  
  return (
    <>
      <div 
        className={`relative ${type === 'thumb' ? '' : 'cursor-pointer'} ${className}`}
        onClick={handleClick}
        {...props}
      >
        <img
          src={src}
          alt={alt}
          className={`${typeClasses[type]} ${type !== 'thumb' && showModal ? 'hover:opacity-90 transition-opacity' : ''}`}
          onError={(e) => {
            e.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23ddd" width="200" height="200"/%3E%3Ctext fill="%23999" font-family="sans-serif" font-size="20" x="50%25" y="50%25" text-anchor="middle" dy=".3em"%3EImage%3C/text%3E%3C/svg%3E'
          }}
        />
        {type !== 'thumb' && showModal && (
          <div className="absolute inset-0 bg-black bg-opacity-0 hover:bg-opacity-20 transition-all duration-200 flex items-center justify-center rounded-lg">
            <ZoomIn size={24} className="text-white opacity-0 hover:opacity-100 transition-opacity" />
          </div>
        )}
      </div>
      
      {/* Modal plein écran */}
      {isModalOpen && (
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

SGICImagePreview.displayName = 'SGICImagePreview'

export default memo(SGICImagePreview)

