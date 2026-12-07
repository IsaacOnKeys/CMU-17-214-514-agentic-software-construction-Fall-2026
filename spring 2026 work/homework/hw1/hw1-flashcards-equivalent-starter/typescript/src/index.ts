import { FlashcardSession } from './core/flashcardSession.js'
import { loadCards } from './io/cardLoader.js'
import { newCardShuffler } from './organizers/cardShuffler.js'

/**
 * Starter entry point.
 *
 * This file is intentionally hard-coded. For the assignment, replace this setup
 * with command-line parsing using an external CLI library.
 */
async function main (): Promise<void> {
  const deck = await loadCards('cards/sample.cards')
  const session = new FlashcardSession(deck, newCardShuffler(), 1, false)
  await session.run()
}

main().catch(error => {
  console.error(error instanceof Error ? error.message : String(error))
  process.exitCode = 1
})
