import assert from 'node:assert/strict'
import test from 'node:test'
import { loadCards } from '../src/io/cardLoader.js'

test('loads sample cards', async () => {
  const deck = await loadCards('cards/sample.cards')
  assert.equal(deck.cards().length, 4)
  assert.equal(deck.cards()[0].question, 'What is encapsulation?')
})
