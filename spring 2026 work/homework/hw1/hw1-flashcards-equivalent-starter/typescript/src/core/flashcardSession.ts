import { createInterface } from 'node:readline/promises'
import { stdin as input, stdout as output } from 'node:process'
import { CardDeck } from './cardDeck.js'
import { CardOrganizer } from './cardOrganizer.js'
import { Card } from './card.js'

/** Runs a text-based flashcard session. */
export class FlashcardSession {
  constructor (
    private readonly deck: CardDeck,
    private readonly organizer: CardOrganizer,
    private readonly requiredCorrectAnswers: number,
    private readonly inverted: boolean
  ) {
    if (!Number.isInteger(requiredCorrectAnswers) || requiredCorrectAnswers < 1) {
      throw new Error('requiredCorrectAnswers must be a positive integer')
    }
  }

  async run (): Promise<void> {
    const readline = createInterface({ input, output })
    try {
      let remaining: Card[] = [...this.deck.cards()]
      while (remaining.length > 0) {
        const round = this.organizer.organize(remaining)
        for (const card of round) {
          const supplied = await readline.question(`Q: ${card.prompt(this.inverted)}\nA: `)
          const correct = card.expectedAnswer(this.inverted).toLowerCase() === supplied.trim().toLowerCase()
          card.recordAnswer(supplied, correct)
          console.log(correct ? 'Correct.' : `Incorrect. Expected: ${card.expectedAnswer(this.inverted)}`)
        }
        remaining = remaining.filter(card => card.correctAnswerCount() < this.requiredCorrectAnswers)
      }
      console.log('Done.')
    } finally {
      readline.close()
    }
  }
}
