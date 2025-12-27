/**
 * App Layout Component
 *
 * Main application layout with sidebar navigation.
 * Used for authenticated routes.
 */

import React from 'react'
import { Outlet } from 'react-router-dom'
import { useAppStore } from '@/store/useAppStore'
import { colors, spacing, shadows, transitions } from '@/core/theme'

export const AppLayout: React.FC = () => {
  const { sidebarOpen, toggleSidebar } = useAppStore()

  const sidebarStyles: React.CSSProperties = {
    position: 'fixed',
    top: 0,
    left: 0,
    height: '100vh',
    width: sidebarOpen ? '256px' : '64px',
    backgroundColor: colors.neutral[900],
    color: colors.text.inverse,
    transition: `width ${transitions.base}`,
    boxShadow: shadows.lg,
    zIndex: 1000,
    overflow: 'hidden',
  }

  const headerStyles: React.CSSProperties = {
    height: '64px',
    display: 'flex',
    alignItems: 'center',
    padding: `0 ${spacing[4]}`,
    borderBottom: `1px solid ${colors.neutral[800]}`,
  }

  const mainStyles: React.CSSProperties = {
    marginLeft: sidebarOpen ? '256px' : '64px',
    transition: `margin-left ${transitions.base}`,
    minHeight: '100vh',
    backgroundColor: colors.background.subtle,
  }

  const contentStyles: React.CSSProperties = {
    padding: spacing[8],
    maxWidth: '1400px',
    margin: '0 auto',
  }

  return (
    <div style={{ display: 'flex' }}>
      {/* Sidebar */}
      <aside style={sidebarStyles}>
        <div style={headerStyles}>
          <button
            onClick={toggleSidebar}
            style={{
              background: 'transparent',
              border: 'none',
              color: colors.text.inverse,
              cursor: 'pointer',
              fontSize: '1.25rem',
              padding: spacing[2],
            }}
          >
            ☰
          </button>
          {sidebarOpen && (
            <h1
              style={{
                marginLeft: spacing[4],
                fontSize: '1.125rem',
                fontWeight: '600',
              }}
            >
              HR SaaS
            </h1>
          )}
        </div>

        <nav style={{ padding: spacing[4] }}>
          {/* Navigation items will be added in future tasks */}
          <p
            style={{
              fontSize: '0.75rem',
              color: colors.neutral[400],
              textAlign: 'center',
              marginTop: spacing[8],
            }}
          >
            {sidebarOpen ? 'Navigation coming soon' : '...'}
          </p>
        </nav>
      </aside>

      {/* Main Content */}
      <main style={mainStyles}>
        <div style={contentStyles}>
          <Outlet />
        </div>
      </main>
    </div>
  )
}
