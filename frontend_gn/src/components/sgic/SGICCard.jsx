import { memo } from 'react'

/**
 * Composant Card standardisé SGIC
 * Taille standard: 360px × 220px (min-height)
 * Padding: 16px
 * Border-radius: 12px
 */
const SGICCard = ({
  children,
  className = '',
  variant = 'standard', // 'standard' | 'full'
  hover = true,
  onClick,
  ...props
}) => {
  const baseClasses = 'sgic-card bg-white border border-gray-200 shadow-sm transition-all duration-200'
  
  const variantClasses = {
    standard: 'sgic-card',
    full: 'sgic-card-full',
  }
  
  const hoverClasses = hover ? 'hover:shadow-md cursor-pointer' : ''
  const clickableClasses = onClick ? 'cursor-pointer' : ''
  
  const Component = onClick ? 'button' : 'div'
  
  return (
    <Component
      className={`${baseClasses} ${variantClasses[variant]} ${hoverClasses} ${clickableClasses} ${className}`}
      onClick={onClick}
      {...props}
    >
      {children}
    </Component>
  )
}

SGICCard.displayName = 'SGICCard'

export default memo(SGICCard)

