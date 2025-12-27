/**
 * Application routing configuration
 *
 * Uses nested layouts:
 * - RootLayout: Global wrapper with ErrorBoundary
 * - AppLayout: Authenticated app shell with sidebar
 */

import { createBrowserRouter } from 'react-router-dom'
import { RootLayout, AppLayout } from '@/layouts'
import { ExamplePage } from '@/features/example'

export const router = createBrowserRouter([
  {
    path: '/',
    element: <RootLayout />,
    children: [
      {
        path: '/',
        element: <AppLayout />,
        children: [
          {
            index: true,
            element: <ExamplePage />,
          },
        ],
      },
    ],
  },
])
