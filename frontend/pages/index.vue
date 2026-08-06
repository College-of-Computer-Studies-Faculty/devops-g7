<script setup lang="ts">
// Ask the API for the student list.
//
// If the API is not running, this page still loads — you get the layout and a notice
// instead of an error screen. That is on purpose. On Day 1 you will deploy this
// frontend on its own, with no API behind it, and you should still see something real
// in the browser.

const config = useRuntimeConfig()
const apiBase = config.public.apiBase

const { data, error, pending } = await useAsyncData<Student[]>(
  'students',
  () => $fetch(`${apiBase}/api/students`),
  { default: () => [] },
)

const students = computed(() => sortByStudentNo(data.value ?? []))
const counts = computed(() => countByProgram(students.value))
</script>

<template>
  <main>
    <div v-if="pending" class="notice">
      Loading…
    </div>

    <!-- No API yet. Expected on Day 1 — the frontend is deployed by itself. -->
    <div v-else-if="error" class="notice warn">
      <strong>The API is not connected.</strong>
      <p>
        This page is running, but it has nowhere to get student data from.
        It is looking for the API at <code>{{ apiBase }}</code>.
      </p>
      <p class="hint">
        On Day 2 you will start the API and the database alongside this page, and the
        table below will fill in.
      </p>
    </div>

    <template v-else>
      <div class="summary">
        <span v-for="(count, program) in counts" :key="program" class="pill">
          {{ program }}: {{ count }}
        </span>
      </div>

      <table>
        <thead>
          <tr>
            <th>Student No.</th>
            <th>Name</th>
            <th>Year</th>
            <th>Program</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="student in students" :key="student.id">
            <td class="mono">{{ student.student_no }}</td>
            <td>{{ student.full_name }}</td>
            <td>{{ yearLabel(student.year_level) }}</td>
            <td>{{ student.program_code }}</td>
          </tr>
        </tbody>
      </table>

      <p v-if="students.length === 0" class="notice">
        No students yet.
      </p>
    </template>
  </main>
</template>

<style scoped>
.notice {
  padding: 1rem 1.25rem;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: #fff;
  color: var(--muted);
}

.notice.warn {
  background: var(--warn-bg);
  border-color: var(--warn-line);
  color: var(--ink);
}

.notice p { margin: 0.5rem 0 0; }
.notice .hint { color: var(--muted); font-size: 0.9rem; }

.summary {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  margin-bottom: 1rem;
}

.pill {
  background: var(--accent);
  color: #fff;
  border-radius: 999px;
  padding: 0.15rem 0.7rem;
  font-size: 0.8rem;
}

table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border: 1px solid var(--line);
  border-radius: 8px;
  overflow: hidden;
}

th, td {
  text-align: left;
  padding: 0.6rem 0.85rem;
  border-bottom: 1px solid var(--line);
}

th {
  background: #f4f4f4;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--muted);
}

tbody tr:last-child td { border-bottom: none; }

.mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }

code {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  background: rgba(0, 0, 0, 0.06);
  padding: 0.1rem 0.3rem;
  border-radius: 4px;
}
</style>
