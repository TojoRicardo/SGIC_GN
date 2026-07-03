import { memo } from 'react'

/**
 * Composant Section standardisé SGIC
 * Espacement entre sections: 32px
 * Padding interne: selon besoin
 */
const SGICSection = ({
  children,
  title,
  subtitle,
  className = '',
  spacing = true, // Ajoute l'espacement de 32px en bas
  ...props
}) => {
  const spacingClass = spacing ? 'sgic-section-spacing' : ''
  
  return (
    <section className={`sgic-section ${spacingClass} ${className}`} {...props}>
      {title && (
        <h2 className="sgic-section-title text-subtitle font-semibold mb-4">
          {title}
        </h2>
      )}
      {subtitle && (
        <p className="text-secondary mb-4">
          {subtitle}
        </p>
      )}
      {children}
    </section>
  )
}

SGICSection.displayName = 'SGICSection'

export default memo(SGICSection)

