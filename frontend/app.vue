<template>
  <div class="page">
    <header>
      <h1>Enrollment System - Group 7</h1>
      <!-- Make it yours: replace this with your team name or number. -->
      <p class="sub">Noriel's Team</p>
    </header>

    <NuxtPage />

    <footer>
      <p>DevOps Training sample application</p>
    </footer>
  </div>
</template>

<style>
:root {
  --ink: #1a1a1a;
  --muted: #6b6b6b;
  --line: #e3e3e3;
  --accent: #14532d;
  --warn-bg: #fff8e6;
  --warn-line: #e0b44a;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  color: var(--ink);
  background: #fafafa;
  line-height: 1.5;
}

.page {
  max-width: 900px;
  margin: 0 auto;
  padding: 2rem 1.25rem 3rem;
}

header h1 {
  margin: 0;
  font-size: 1.9rem;
  letter-spacing: -0.02em;
}

header .sub {
  margin: 0.25rem 0 2rem;
  color: var(--muted);
}

footer {
  margin-top: 3rem;
  padding-top: 1rem;
  border-top: 1px solid var(--line);
  color: var(--muted);
  font-size: 0.85rem;
}
</style>
