import assert from 'node:assert/strict'
import test from 'node:test'
import { Card } from '../src/core/card.js'
import { newRecentMistakesFirstSorter } from '../src/organizers/recentMistakesFirstSorter.js'

test('puts cards missed most recently first and preserves relative order within groups', () => {
  const correct = new Card('correct', 'answer')
  correct.recordAnswer('answer', true)

  const recentMistakeOne = new Card('recent mistake one', 'answer')
  recentMistakeOne.recordAnswer('wrong', false)

  const neverAnswered = new Card('never answered', 'answer')

  const recentMistakeTwo = new Card('recent mistake two', 'answer')
  recentMistakeTwo.recordAnswer('wrong', false)

  const recovered = new Card('recovered', 'answer')
  recovered.recordAnswer('wrong', false)
  recovered.recordAnswer('answer', true)

  const input = [correct, recentMistakeOne, neverAnswered, recentMistakeTwo, recovered]
  const ordered = newRecentMistakesFirstSorter().organize(input)

  assert.deepEqual(ordered, [recentMistakeOne, recentMistakeTwo, correct, neverAnswered, recovered])
})

test('leaves order unchanged when there are no recent mistakes', () => {
  const first = new Card('first', 'answer')
  first.recordAnswer('answer', true)

  const second = new Card('second', 'answer')

  const third = new Card('third', 'answer')
  third.recordAnswer('wrong', false)
  third.recordAnswer('answer', true)

  const input = [first, second, third]
  const ordered = newRecentMistakesFirstSorter().organize(input)

  assert.deepEqual(ordered, input)
})

test('does not mutate input array', () => {
  const first = new Card('first', 'answer')
  const second = new Card('second', 'answer')
  second.recordAnswer('wrong', false)
  const input = [first, second]

  newRecentMistakesFirstSorter().organize(input)

  assert.deepEqual(input, [first, second])
})
