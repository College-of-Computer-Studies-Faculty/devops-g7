// Vitest configuration.
//
// The tests only cover the plain functions in utils/, so they need no browser and no
// Nuxt runtime — which is exactly why they are fast enough to run on every push.

import { defineConfig } from 'vitest/config'

export default defineConfig({
  test: {
    environment: 'node',
    include: ['tests/**/*.test.ts'],
  },
})
