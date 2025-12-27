/**
 * Loading Component
 *
 * Provides consistent loading states across the application.
 * Supports both spinner and skeleton variants.
 */

import React from 'react'
import { colors, spacing, borderRadius } from '@/core/theme'

interface LoadingProps {
  /** Variant of loading indicator */
  variant?: 'spinner' | 'skeleton'
  /** Size of the loading indicator */
  size?: 'sm' | 'md' | 'lg'
  /** Text to display below spinner (spinner variant only) */
  text?: string
  /** Full screen overlay mode */
  fullScreen?: boolean
}

const sizeMap = {
  sm: '24px',
  md: '40px',
  lg: '64px',
}

export const Loading: React.FC<LoadingProps> = ({
  variant = 'spinner',
  size = 'md',
  text,
  fullScreen = false,
}) => {
  const spinnerSize = sizeMap[size]

  const spinnerStyles: React.CSSProperties = {
    width: spinnerSize,
    height: spinnerSize,
    border: `3px solid ${colors.neutral[200]}`,
    borderTop: `3px solid ${colors.primary[600]}`,
    borderRadius: borderRadius.full,
    animation: 'spin 0.8s linear infinite',
  }

  const containerStyles: React.CSSProperties = fullScreen
    ? {
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        backgroundColor: 'rgba(255, 255, 255, 0.9)',
        zIndex: 9999,
      }
    : {
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        padding: spacing[4],
      }

  if (variant === 'skeleton') {
    return (
      <div
        style={{
          width: '100%',
          padding: spacing[4],
        }}
      >
        <div
          style={{
            height: spacing[6],
            backgroundColor: colors.neutral[200],
            borderRadius: borderRadius.md,
            marginBottom: spacing[3],
            animation: 'pulse 1.5s ease-in-out infinite',
          }}
        />
        <div
          style={{
            height: spacing[4],
            backgroundColor: colors.neutral[200],
            borderRadius: borderRadius.md,
            marginBottom: spacing[3],
            width: '80%',
            animation: 'pulse 1.5s ease-in-out infinite',
          }}
        />
        <div
          style={{
            height: spacing[4],
            backgroundColor: colors.neutral[200],
            borderRadius: borderRadius.md,
            width: '60%',
            animation: 'pulse 1.5s ease-in-out infinite',
          }}
        />
      </div>
    )
  }

  return (
    <>
      <style>
        {`
          @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
          }
          @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
          }
        `}
      </style>
      <div style={containerStyles}>
        <div style={spinnerStyles} role="status" aria-label="Loading" />
        {text && (
          <p
            style={{
              marginTop: spacing[3],
              color: colors.text.secondary,
              fontSize: '0.875rem',
            }}
          >
            {text}
          </p>
        )}
      </div>
    </>
  )
}

/**
 * Skeleton Loading Component
 *
 * Used for content placeholders while data loads.
 */
export const Skeleton: React.FC<{ count?: number }> = ({ count = 3 }) => {
  return (
    <div style={{ width: '100%' }}>
      {Array.from({ length: count }).map((_, i) => (
        <div
          key={i}
          style={{
            height: spacing[4],
            backgroundColor: colors.neutral[200],
            borderRadius: borderRadius.md,
            marginBottom: spacing[3],
            animation: 'pulse 1.5s ease-in-out infinite',
          }}
        />
      ))}
    </div>
  )
}
