// Small helpers used by the page.
//
// These are plain functions — no Nuxt, no browser, no database. That is deliberate:
// they are the easiest possible thing to write a test for, and they are what your CI
// pipeline will check in Lab 2.

export interface Student {
  id: number
  student_no: string
  full_name: string
  year_level: number
  program_code: string
  program_name: string
}

/** Turn a year level into something a person would say: 1 -> "1st Year". */
export function yearLabel(yearLevel: number): string {
  const names = ['1st year', '2nd Year', '3rd Year', '4th Year', '5th Year']
  return names[yearLevel - 1] ?? `Year ${yearLevel}`
}

/** Sort students by student number, lowest first. Does not modify the original list. */
export function sortByStudentNo(students: Student[]): Student[] {
  return [...students].sort((a, b) => a.student_no.localeCompare(b.student_no))
}

/** How many students are in each programme, e.g. { BSCS: 2, BSIT: 1 }. */
export function countByProgram(students: Student[]): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const student of students) {
    counts[student.program_code] = (counts[student.program_code] ?? 0) + 1
  }
  return counts
}
