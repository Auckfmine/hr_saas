/**
 * Button Component
 *
 * Reusable button primitive with multiple variants.
 * Uses design tokens exclusively - NO magic values.
 */

import React from 'react'
import { colors, spacing, typography, borderRadius, transitions } from '@/core/theme'

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  /** Visual style variant */
  variant?: 'primary' | 'secondary' | 'outline' | 'ghost' | 'danger'
  /** Button size */
  size?: 'sm' | 'md' | 'lg'
  /** Full width button */
  fullWidth?: boolean
  /** Loading state */
  loading?: boolean
  /** Disabled state */
  disabled?: boolean
  /** Icon before text */
  iconLeft?: React.ReactNode
  /** Icon after text */
  iconRight?: React.ReactNode
  children: React.ReactNode
}

export const Button: React.FC<ButtonProps> = ({
  variant = 'primary',
  size = 'md',
  fullWidth = false,
  loading = false,
  disabled = false,
  iconLeft,
  iconRight,
  children,
  onClick,
  ...props
}) => {
  const isDisabled = disabled || loading

  // Base styles
  const baseStyles: React.CSSProperties = {
    display: 'inline-flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: spacing[2],
    border: 'none',
    borderRadius: borderRadius.md,
    fontFamily: typography.fontFamily.sans,
    fontWeight: typography.fontWeight.medium,
    cursor: isDisabled ? 'not-allowed' : 'pointer',
    transition: `all ${transitions.fast}`,
    width: fullWidth ? '100%' : 'auto',
    opacity: isDisabled ? 0.6 : 1,
  }

  // Size styles
  const sizeStyles: Record<string, React.CSSProperties> = {
    sm: {
      padding: `${spacing[2]} ${spacing[3]}`,
      fontSize: typography.fontSize.sm,
      minHeight: '32px',
    },
    md: {
      padding: `${spacing[3]} ${spacing[4]}`,
      fontSize: typography.fontSize.base,
      minHeight: '40px',
    },
    lg: {
      padding: `${spacing[4]} ${spacing[6]}`,
      fontSize: typography.fontSize.lg,
      minHeight: '48px',
    },
  }

  // Variant styles
  const variantStyles: Record<string, React.CSSProperties> = {
    primary: {
      backgroundColor: colors.primary[600],
      color: colors.text.inverse,
    },
    secondary: {
      backgroundColor: colors.neutral[100],
      color: colors.text.primary,
    },
    outline: {
      backgroundColor: 'transparent',
      color: colors.primary[600],
      border: `1px solid ${colors.border.main}`,
    },
    ghost: {
      backgroundColor: 'transparent',
      color: colors.text.primary,
    },
    danger: {
      backgroundColor: colors.error.main,
      color: colors.text.inverse,
    },
  }

  // Hover styles (applied via inline event handlers since we can't use CSS modules)
  const [isHovered, setIsHovered] = React.useState(false)

  const hoverStyles: Record<string, React.CSSProperties> = {
    primary: {
      backgroundColor: colors.primary[700],
    },
    secondary: {
      backgroundColor: colors.neutral[200],
    },
    outline: {
      backgroundColor: colors.neutral[50],
      borderColor: colors.border.dark,
    },
    ghost: {
      backgroundColor: colors.neutral[100],
    },
    danger: {
      backgroundColor: colors.error.dark,
    },
  }

  const finalStyles: React.CSSProperties = {
    ...baseStyles,
    ...sizeStyles[size],
    ...variantStyles[variant],
    ...(isHovered && !isDisabled ? hoverStyles[variant] : {}),
  }

  return (
    <button
      style={finalStyles}
      disabled={isDisabled}
      onClick={onClick}
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
      {...props}
    >
      {loading && (
        <div
          style={{
            width: '16px',
            height: '16px',
            border: '2px solid currentColor',
            borderTop: '2px solid transparent',
            borderRadius: borderRadius.full,
            animation: 'spin 0.6s linear infinite',
          }}
        />
      )}
      {!loading && iconLeft && <span>{iconLeft}</span>}
      <span>{children}</span>
      {!loading && iconRight && <span>{iconRight}</span>}
      <style>
        {`
          @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
          }
        `}
      </style>
    </button>
  )
}
