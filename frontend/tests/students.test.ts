// Tests for the helper functions in utils/students.ts.
//
// These are the tests your CI pipeline runs in Lab 2. Each one is three lines: make
// some data, call the function, check the answer. If you have never written a test
// before, that is genuinely all it is.
//
// Run them yourself:  npm test

import { describe, expect, it } from 'vitest'

import { countByProgram, sortByStudentNo, yearLabel } from '../utils/students'
import type { Student } from '../utils/students'

function student(overrides: Partial<Student> = {}): Student {
  return {
    id: 1,
    student_no: '2023-0001',
    full_name: 'Ana Reyes',
    year_level: 3,
    program_code: 'BSCS',
    program_name: 'BS Computer Science',
    ...overrides,
  }
}

describe('yearLabel', () => {
  it('names the ordinary year levels', () => {
    expect(yearLabel(1)).toBe('1st Year')
    expect(yearLabel(4)).toBe('4th Year')
  })

  it('falls back to a plain label for anything unexpected', () => {
    expect(yearLabel(9)).toBe('Year 9')
  })
})

describe('sortByStudentNo', () => {
  it('puts the lowest student number first', () => {
    const students = [
      student({ id: 1, student_no: '2024-0087' }),
      student({ id: 2, student_no: '2022-0114' }),
    ]

    const sorted = sortByStudentNo(students)

    expect(sorted[0].student_no).toBe('2022-0114')
  })

  it('leaves the original list alone', () => {
    const students = [
      student({ id: 1, student_no: '2024-0087' }),
      student({ id: 2, student_no: '2022-0114' }),
    ]

    sortByStudentNo(students)

    expect(students[0].student_no).toBe('2024-0087')
  })
})

describe('countByProgram', () => {
  it('counts the students in each programme', () => {
    const students = [
      student({ id: 1, program_code: 'BSCS' }),
      student({ id: 2, program_code: 'BSCS' }),
      student({ id: 3, program_code: 'BSIT' }),
    ]

    expect(countByProgram(students)).toEqual({ BSCS: 2, BSIT: 1 })
  })

  it('returns nothing for an empty list', () => {
    expect(countByProgram([])).toEqual({})
  })
})
