/**
 * Root Layout Component
 *
 * Top-level layout wrapper for the entire application.
 * Contains ErrorBoundary and global UI structure.
 */

import React from 'react'
import { Outlet } from 'react-router-dom'
import { ErrorBoundary } from '@/shared/components'
import { colors, spacing } from '@/core/theme'

export const RootLayout: React.FC = () => {
  return (
    <ErrorBoundary>
      <div
        style={{
          minHeight: '100vh',
          backgroundColor: colors.background.default,
          fontFamily: "'Inter', system-ui, -apple-system, sans-serif",
        }}
      >
        <Outlet />
      </div>
    </ErrorBoundary>
  )
}
