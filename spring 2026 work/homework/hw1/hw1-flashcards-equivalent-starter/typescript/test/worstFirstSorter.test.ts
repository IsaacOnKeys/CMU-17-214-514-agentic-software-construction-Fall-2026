import assert from 'node:assert/strict'
import test from 'node:test'
import { Card } from '../src/core/card.js'
import { newWorstFirstSorter } from '../src/organizers/worstFirstSorter.js'

test('puts lower correctness rate first', () => {
  const good = new Card('good', 'answer')
  good.recordAnswer('answer', true)
  good.recordAnswer('answer', true)

  const bad = new Card('bad', 'answer')
  bad.recordAnswer('wrong', false)
  bad.recordAnswer('answer', true)

  const ordered = newWorstFirstSorter().organize([good, bad])
  assert.deepEqual(ordered, [bad, good])
})
