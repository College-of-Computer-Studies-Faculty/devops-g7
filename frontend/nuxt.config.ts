// Nuxt configuration.
//
// The only setting that really matters here is apiBase — where the frontend looks for
// the API. It comes from an environment variable so the same built image works on your
// laptop and on a server, without editing code. You will use that on Day 2, when the
// API stops being "localhost" and becomes a service name.

export default defineNuxtConfig({
  compatibilityDate: '2024-11-01',
  devtools: { enabled: false },
  modules: ['@nuxt/eslint'],

  runtimeConfig: {
    public: {
      // Override with NUXT_PUBLIC_API_BASE. Default suits running the API locally.
      apiBase: 'http://localhost:8000',
    },
  },
})
