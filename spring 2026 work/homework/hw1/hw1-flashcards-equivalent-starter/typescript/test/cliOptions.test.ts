import assert from 'node:assert/strict'
import test from 'node:test'
import { parseCliArgs } from '../src/cli/cliOptions.js'

test('parses required card file and defaults', () => {
  const options = parseCliArgs(['cards/sample.cards'])

  assert.equal(options.cardFile, 'cards/sample.cards')
  assert.equal(options.order, 'random')
  assert.equal(options.repetitions, undefined)
  assert.equal(options.invertCards, false)
  assert.equal(options.helpRequested, false)
})

test('parses all supported options together', () => {
  const options = parseCliArgs([
    'cards/sample.cards',
    '--order', 'recent-mistakes-first',
    '--repetitions', '3',
    '--invertCards'
  ])

  assert.equal(options.cardFile, 'cards/sample.cards')
  assert.equal(options.order, 'recent-mistakes-first')
  assert.equal(options.repetitions, 3)
  assert.equal(options.invertCards, true)
  assert.equal(options.helpRequested, false)
})

test('parses help without requiring card file', () => {
  const options = parseCliArgs(['--help', '--order', 'worst-first'])

  assert.equal(options.helpRequested, true)
})

test('rejects unknown order', () => {
  assert.throws(() => parseCliArgs(['cards/sample.cards', '--order', 'alphabetical']))
})

test('rejects negative repetitions', () => {
  assert.throws(() => parseCliArgs(['cards/sample.cards', '--repetitions', '-1']))
})

test('rejects missing card file unless help was requested', () => {
  assert.throws(() => parseCliArgs(['--order', 'random']))
})
