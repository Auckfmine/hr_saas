/**
 * Example Feature Page
 *
 * Demonstrates the complete frontend architecture:
 * - Design tokens usage
 * - Shared components (Card, Button, Loading)
 * - Layout integration
 * - TanStack Query pattern (ready for API integration)
 * - Zustand state management
 */

import React from 'react'
import { useAppStore } from '@/store/useAppStore'
import { Card, CardGrid, Button, Loading } from '@/shared/components'
import { colors, spacing, typography } from '@/core/theme'

export const ExamplePage: React.FC = () => {
  const { theme, setTheme, sidebarOpen } = useAppStore()
  const [isLoading, setIsLoading] = React.useState(false)

  const handleTestLoading = () => {
    setIsLoading(true)
    setTimeout(() => setIsLoading(false), 2000)
  }

  const handleToggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light')
  }

  if (isLoading) {
    return <Loading text="Loading example data..." />
  }

  return (
    <div>
      {/* Page Header */}
      <div style={{ marginBottom: spacing[8] }}>
        <h1
          style={{
            fontSize: typography.fontSize['3xl'],
            fontWeight: typography.fontWeight.bold,
            color: colors.text.primary,
            marginBottom: spacing[2],
          }}
        >
          Frontend Architecture Example
        </h1>
        <p
          style={{
            fontSize: typography.fontSize.lg,
            color: colors.text.secondary,
          }}
        >
          This page demonstrates all the frontend patterns and components.
        </p>
      </div>

      {/* State Management Demo */}
      <Card
        title="State Management (Zustand)"
        subtitle="Client/UI state only - NO server data"
        shadow="md"
        padding="lg"
        style={{ marginBottom: spacing[6] }}
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: spacing[4] }}>
          <div>
            <p style={{ color: colors.text.secondary, marginBottom: spacing[2] }}>
              <strong>Current Theme:</strong> {theme}
            </p>
            <Button variant="secondary" onClick={handleToggleTheme}>
              Toggle Theme (stored in localStorage)
            </Button>
          </div>
          <div>
            <p style={{ color: colors.text.secondary, marginBottom: spacing[2] }}>
              <strong>Sidebar State:</strong> {sidebarOpen ? 'Open' : 'Closed'}
            </p>
            <p style={{ fontSize: typography.fontSize.sm, color: colors.text.secondary }}>
              Toggle using the menu icon in the sidebar
            </p>
          </div>
        </div>
      </Card>

      {/* Components Demo */}
      <Card
        title="Shared Components"
        subtitle="Reusable UI primitives with design tokens"
        shadow="md"
        padding="lg"
        style={{ marginBottom: spacing[6] }}
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: spacing[6] }}>
          {/* Buttons */}
          <div>
            <h3
              style={{
                fontSize: typography.fontSize.lg,
                fontWeight: typography.fontWeight.semibold,
                marginBottom: spacing[3],
              }}
            >
              Buttons
            </h3>
            <div style={{ display: 'flex', gap: spacing[3], flexWrap: 'wrap' }}>
              <Button variant="primary">Primary</Button>
              <Button variant="secondary">Secondary</Button>
              <Button variant="outline">Outline</Button>
              <Button variant="ghost">Ghost</Button>
              <Button variant="danger">Danger</Button>
              <Button variant="primary" size="sm">
                Small
              </Button>
              <Button variant="primary" size="lg">
                Large
              </Button>
              <Button variant="primary" loading>
                Loading
              </Button>
              <Button variant="primary" disabled>
                Disabled
              </Button>
            </div>
          </div>

          {/* Loading States */}
          <div>
            <h3
              style={{
                fontSize: typography.fontSize.lg,
                fontWeight: typography.fontWeight.semibold,
                marginBottom: spacing[3],
              }}
            >
              Loading States
            </h3>
            <Button variant="secondary" onClick={handleTestLoading}>
              Test Loading State (2s)
            </Button>
          </div>
        </div>
      </Card>

      {/* Card Grid Demo */}
      <div style={{ marginBottom: spacing[6] }}>
        <h2
          style={{
            fontSize: typography.fontSize['2xl'],
            fontWeight: typography.fontWeight.bold,
            marginBottom: spacing[4],
          }}
        >
          Card Grid Layout
        </h2>
        <CardGrid columns={3} gap="md">
          <Card
            title="Feature 1"
            subtitle="Coming soon"
            padding="md"
            shadow="sm"
            footer={
              <Button variant="outline" size="sm" fullWidth>
                Learn More
              </Button>
            }
          >
            <p style={{ color: colors.text.secondary }}>
              This is an example card with a footer action.
            </p>
          </Card>

          <Card
            title="Feature 2"
            subtitle="In development"
            padding="md"
            shadow="sm"
            footer={
              <Button variant="outline" size="sm" fullWidth>
                Learn More
              </Button>
            }
          >
            <p style={{ color: colors.text.secondary }}>
              Cards can have titles, subtitles, and footer actions.
            </p>
          </Card>

          <Card
            title="Feature 3"
            subtitle="Planned"
            padding="md"
            shadow="sm"
            footer={
              <Button variant="outline" size="sm" fullWidth>
                Learn More
              </Button>
            }
          >
            <p style={{ color: colors.text.secondary }}>
              All styling uses design tokens - no magic numbers.
            </p>
          </Card>
        </CardGrid>
      </div>

      {/* Architecture Notes */}
      <Card title="Architecture Notes" shadow="md" padding="lg">
        <div style={{ display: 'flex', flexDirection: 'column', gap: spacing[4] }}>
          <div>
            <h4
              style={{
                fontSize: typography.fontSize.base,
                fontWeight: typography.fontWeight.semibold,
                marginBottom: spacing[2],
              }}
            >
              ✅ State Management Pattern
            </h4>
            <ul
              style={{
                paddingLeft: spacing[5],
                color: colors.text.secondary,
                lineHeight: typography.lineHeight.relaxed,
              }}
            >
              <li>
                <strong>Server State:</strong> Use TanStack Query (React Query) - for API data
              </li>
              <li>
                <strong>Client/UI State:</strong> Use Zustand - for sidebar, modals, theme, etc.
              </li>
              <li>Never mix the two - strict separation</li>
            </ul>
          </div>

          <div>
            <h4
              style={{
                fontSize: typography.fontSize.base,
                fontWeight: typography.fontWeight.semibold,
                marginBottom: spacing[2],
              }}
            >
              ✅ Design Tokens
            </h4>
            <ul
              style={{
                paddingLeft: spacing[5],
                color: colors.text.secondary,
                lineHeight: typography.lineHeight.relaxed,
              }}
            >
              <li>All colors, spacing, typography from tokens</li>
              <li>NO magic numbers in components</li>
              <li>Consistent design system across entire app</li>
            </ul>
          </div>

          <div>
            <h4
              style={{
                fontSize: typography.fontSize.base,
                fontWeight: typography.fontWeight.semibold,
                marginBottom: spacing[2],
              }}
            >
              ✅ Feature-Based Structure
            </h4>
            <ul
              style={{
                paddingLeft: spacing[5],
                color: colors.text.secondary,
                lineHeight: typography.lineHeight.relaxed,
              }}
            >
              <li>Features organized by domain (employees, leave, time-tracking, etc.)</li>
              <li>Each feature contains its own components, hooks, and queries</li>
              <li>Shared components live in src/shared/components</li>
            </ul>
          </div>
        </div>
      </Card>
    </div>
  )
}
