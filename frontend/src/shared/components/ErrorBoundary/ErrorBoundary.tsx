/**
 * Error Boundary Component
 *
 * Catches JavaScript errors in child components and displays fallback UI.
 * Required for production-grade React applications.
 */

import React, { Component, ErrorInfo, ReactNode } from 'react'
import { colors, spacing, typography } from '@/core/theme'

interface Props {
  children: ReactNode
  fallback?: ReactNode
}

interface State {
  hasError: boolean
  error: Error | null
}

export class ErrorBoundary extends Component<Props, State> {
  constructor(props: Props) {
    super(props)
    this.state = { hasError: false, error: null }
  }

  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error }
  }

  componentDidCatch(error: Error, errorInfo: ErrorInfo): void {
    console.error('ErrorBoundary caught an error:', error, errorInfo)
  }

  render(): ReactNode {
    if (this.state.hasError) {
      if (this.props.fallback) {
        return this.props.fallback
      }

      return (
        <div
          style={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            minHeight: '400px',
            padding: spacing[8],
            textAlign: 'center',
          }}
        >
          <div
            style={{
              fontSize: typography.fontSize['4xl'],
              marginBottom: spacing[4],
            }}
          >
            ⚠️
          </div>
          <h2
            style={{
              fontSize: typography.fontSize['2xl'],
              fontWeight: typography.fontWeight.bold,
              color: colors.text.primary,
              marginBottom: spacing[2],
            }}
          >
            Something went wrong
          </h2>
          <p
            style={{
              color: colors.text.secondary,
              marginBottom: spacing[6],
              maxWidth: '500px',
            }}
          >
            We encountered an unexpected error. Please try refreshing the page.
          </p>
          <button
            onClick={() => window.location.reload()}
            style={{
              backgroundColor: colors.primary[600],
              color: colors.text.inverse,
              padding: `${spacing[3]} ${spacing[6]}`,
              borderRadius: '0.375rem',
              border: 'none',
              fontSize: typography.fontSize.base,
              fontWeight: typography.fontWeight.medium,
              cursor: 'pointer',
            }}
          >
            Reload Page
          </button>
          {process.env.NODE_ENV === 'development' && this.state.error && (
            <details
              style={{
                marginTop: spacing[8],
                textAlign: 'left',
                maxWidth: '600px',
                width: '100%',
              }}
            >
              <summary
                style={{
                  cursor: 'pointer',
                  color: colors.text.secondary,
                  fontSize: typography.fontSize.sm,
                }}
              >
                Error Details (Development Only)
              </summary>
              <pre
                style={{
                  marginTop: spacing[4],
                  padding: spacing[4],
                  backgroundColor: colors.neutral[100],
                  borderRadius: '0.375rem',
                  fontSize: typography.fontSize.xs,
                  overflow: 'auto',
                }}
              >
                {this.state.error.toString()}
              </pre>
            </details>
          )}
        </div>
      )
    }

    return this.props.children
  }
}
