/**
 * Global Application Store (Zustand)
 *
 * ONLY for client/UI state that is NOT server data.
 *
 * Use this for:
 * - UI state (sidebar open/closed, modals, etc.)
 * - User preferences (theme, language)
 * - Temporary client-only data
 *
 * DO NOT use for:
 * - Server data (use TanStack Query)
 * - Authentication tokens (use secure storage)
 */

import { create } from 'zustand'
import { devtools, persist } from 'zustand/middleware'

interface AppState {
  // UI State
  sidebarOpen: boolean
  setSidebarOpen: (open: boolean) => void
  toggleSidebar: () => void

  // User Preferences (persisted to localStorage)
  theme: 'light' | 'dark'
  setTheme: (theme: 'light' | 'dark') => void

  // Modals/Dialogs
  activeModal: string | null
  openModal: (modalId: string) => void
  closeModal: () => void
}

export const useAppStore = create<AppState>()(
  devtools(
    persist(
      (set) => ({
        // UI State
        sidebarOpen: true,
        setSidebarOpen: (open) => set({ sidebarOpen: open }),
        toggleSidebar: () => set((state) => ({ sidebarOpen: !state.sidebarOpen })),

        // User Preferences
        theme: 'light',
        setTheme: (theme) => set({ theme }),

        // Modals
        activeModal: null,
        openModal: (modalId) => set({ activeModal: modalId }),
        closeModal: () => set({ activeModal: null }),
      }),
      {
        name: 'app-storage',
        // Only persist user preferences, not transient UI state
        partialize: (state) => ({
          theme: state.theme,
        }),
      }
    ),
    { name: 'AppStore' }
  )
)
