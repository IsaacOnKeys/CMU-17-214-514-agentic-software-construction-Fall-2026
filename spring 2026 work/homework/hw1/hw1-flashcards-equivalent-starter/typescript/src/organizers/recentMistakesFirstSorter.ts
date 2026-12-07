import { Card } from '../core/card.js'
import { CardOrganizer } from '../core/cardOrganizer.js'

/**
 * TODO: implement for the assignment.
 *
 * Required behavior: cards answered incorrectly in the most recent round should
 * appear first, preserving relative order within the incorrect and non-incorrect
 * groups.
 */
export function newRecentMistakesFirstSorter (): CardOrganizer {
  return {
    organize: (_cards: readonly Card[]): Card[] => {
      throw new Error('implement newRecentMistakesFirstSorter')
    }
  }
}
