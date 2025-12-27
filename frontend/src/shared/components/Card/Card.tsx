/**
 * Card Component
 *
 * Container component for content sections.
 * Uses design tokens exclusively - NO magic values.
 */

import React from 'react'
import { colors, spacing, borderRadius, shadows } from '@/core/theme'

export interface CardProps {
  /** Card content */
  children: React.ReactNode
  /** Optional title */
  title?: string
  /** Optional subtitle */
  subtitle?: string
  /** Card padding size */
  padding?: 'none' | 'sm' | 'md' | 'lg'
  /** Shadow elevation */
  shadow?: 'none' | 'sm' | 'base' | 'md' | 'lg'
  /** Optional header actions (e.g., buttons) */
  headerActions?: React.ReactNode
  /** Optional footer content */
  footer?: React.ReactNode
  /** Custom className for additional styling */
  className?: string
  /** Click handler */
  onClick?: () => void
}

export const Card: React.FC<CardProps> = ({
  children,
  title,
  subtitle,
  padding = 'md',
  shadow = 'base',
  headerActions,
  footer,
  className,
  onClick,
}) => {
  const paddingMap = {
    none: spacing[0],
    sm: spacing[4],
    md: spacing[6],
    lg: spacing[8],
  }

  const cardStyles: React.CSSProperties = {
    backgroundColor: colors.background.paper,
    borderRadius: borderRadius.lg,
    border: `1px solid ${colors.border.light}`,
    boxShadow: shadows[shadow],
    cursor: onClick ? 'pointer' : 'default',
    transition: 'all 0.2s ease',
  }

  const headerStyles: React.CSSProperties = {
    padding: `${spacing[5]} ${paddingMap[padding]}`,
    borderBottom: `1px solid ${colors.border.light}`,
    display: 'flex',
    alignItems: 'flex-start',
    justifyContent: 'space-between',
  }

  const titleStyles: React.CSSProperties = {
    margin: spacing[0],
    fontSize: '1.125rem',
    fontWeight: '600',
    color: colors.text.primary,
    lineHeight: '1.5',
  }

  const subtitleStyles: React.CSSProperties = {
    margin: `${spacing[1]} 0 0 0`,
    fontSize: '0.875rem',
    color: colors.text.secondary,
    lineHeight: '1.5',
  }

  const contentStyles: React.CSSProperties = {
    padding: paddingMap[padding],
  }

  const footerStyles: React.CSSProperties = {
    padding: `${spacing[4]} ${paddingMap[padding]}`,
    borderTop: `1px solid ${colors.border.light}`,
    backgroundColor: colors.background.subtle,
    borderBottomLeftRadius: borderRadius.lg,
    borderBottomRightRadius: borderRadius.lg,
  }

  const hasHeader = title || subtitle || headerActions

  return (
    <div style={cardStyles} className={className} onClick={onClick}>
      {hasHeader && (
        <div style={headerStyles}>
          <div style={{ flex: 1 }}>
            {title && <h3 style={titleStyles}>{title}</h3>}
            {subtitle && <p style={subtitleStyles}>{subtitle}</p>}
          </div>
          {headerActions && (
            <div style={{ marginLeft: spacing[4] }}>{headerActions}</div>
          )}
        </div>
      )}

      <div style={contentStyles}>{children}</div>

      {footer && <div style={footerStyles}>{footer}</div>}
    </div>
  )
}

/**
 * CardGrid Component
 *
 * Grid layout for multiple cards.
 */
export interface CardGridProps {
  children: React.ReactNode
  /** Number of columns */
  columns?: 1 | 2 | 3 | 4
  /** Gap between cards */
  gap?: 'sm' | 'md' | 'lg'
}

export const CardGrid: React.FC<CardGridProps> = ({
  children,
  columns = 3,
  gap = 'md',
}) => {
  const gapMap = {
    sm: spacing[4],
    md: spacing[6],
    lg: spacing[8],
  }

  const gridStyles: React.CSSProperties = {
    display: 'grid',
    gridTemplateColumns: `repeat(${columns}, 1fr)`,
    gap: gapMap[gap],
  }

  return <div style={gridStyles}>{children}</div>
}
