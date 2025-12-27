/**
 * Theme System
 *
 * Exports design tokens and theme utilities.
 */

export * from './tokens'

import { colors, spacing, typography, borderRadius, shadows, transitions } from './tokens'

/**
 * Theme object for easy access to all tokens.
 */
export const theme = {
  colors,
  spacing,
  typography,
  borderRadius,
  shadows,
  transitions,
}

export type Theme = typeof theme
