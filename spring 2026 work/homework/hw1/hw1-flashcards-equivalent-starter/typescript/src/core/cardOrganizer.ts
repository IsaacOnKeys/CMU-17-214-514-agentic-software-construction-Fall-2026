import { Card } from './card.js'

/** Chooses an order for studying cards. */
export interface CardOrganizer {
  organize: (cards: readonly Card[]) => Card[]
}
