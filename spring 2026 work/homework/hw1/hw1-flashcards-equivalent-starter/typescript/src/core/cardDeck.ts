import { Card } from './card.js'

/** A collection of flash cards. */
export class CardDeck {
  private readonly cardList: Card[]

  constructor (cards: readonly Card[]) {
    if (cards.length === 0) {
      throw new Error('deck must contain at least one card')
    }
    this.cardList = [...cards]
  }

  cards (): readonly Card[] {
    return [...this.cardList]
  }
}
