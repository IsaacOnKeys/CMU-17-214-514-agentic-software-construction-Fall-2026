import { Card } from '../core/card.js'
import { CardOrganizer } from '../core/cardOrganizer.js'

/** Creates an organizer that puts cards with the lowest historical correctness rate first. */
export function newWorstFirstSorter (): CardOrganizer {
  return {
    organize: (cards: readonly Card[]): Card[] => {
      return [...cards].sort((left, right) => correctnessRate(left) - correctnessRate(right))
    }
  }
}

function correctnessRate (card: Card): number {
  const history = card.answerHistory()
  if (history.length === 0) {
    return 0
  }
  const correct = history.filter(record => record.correct).length
  return correct / history.length
}
