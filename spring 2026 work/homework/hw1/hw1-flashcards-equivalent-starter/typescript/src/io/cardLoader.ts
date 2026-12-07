import { readFile } from 'node:fs/promises'
import { Card } from '../core/card.js'
import { CardDeck } from '../core/cardDeck.js'

/** Loads cards from a UTF-8 question<TAB>answer file. */
export async function loadCards (path: string): Promise<CardDeck> {
  const contents = await readFile(path, 'utf8')
  const cards: Card[] = []
  const lines = contents.split(/\r?\n/)
  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index].trim()
    if (line.length === 0 || line.startsWith('#')) {
      continue
    }
    const parts = line.split('\t')
    if (parts.length !== 2) {
      throw new Error(`invalid card file line ${index + 1}: expected question<TAB>answer`)
    }
    cards.push(new Card(parts[0].trim(), parts[1].trim()))
  }
  return new CardDeck(cards)
}
