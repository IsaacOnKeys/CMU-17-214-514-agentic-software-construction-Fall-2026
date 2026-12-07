import { Card } from '../core/card.js'
import { CardOrganizer } from '../core/cardOrganizer.js'

/** Creates a random card organizer. */
export function newCardShuffler (): CardOrganizer {
  return {
    organize: (cards: readonly Card[]): Card[] => {
      const result = [...cards]
      for (let i = result.length - 1; i > 0; i -= 1) {
        const j = Math.floor(Math.random() * (i + 1))
        const tmp = result[i]
        result[i] = result[j]
        result[j] = tmp
      }
      return result
    }
  }
}
