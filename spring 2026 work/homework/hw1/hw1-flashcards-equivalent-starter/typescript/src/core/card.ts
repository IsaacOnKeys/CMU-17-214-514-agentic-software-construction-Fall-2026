export type AnswerRecord = Readonly<{
  suppliedAnswer: string
  correct: boolean
}>

/** A flash card with a prompt, an answer, and answer history. */
export class Card {
  readonly question: string
  readonly answer: string
  private readonly history: AnswerRecord[] = []

  constructor (question: string, answer: string) {
    if (question.trim().length === 0) {
      throw new Error('question must not be blank')
    }
    if (answer.trim().length === 0) {
      throw new Error('answer must not be blank')
    }
    this.question = question
    this.answer = answer
  }

  recordAnswer (suppliedAnswer: string, correct: boolean): void {
    this.history.push({ suppliedAnswer, correct })
  }

  answerHistory (): readonly AnswerRecord[] {
    return [...this.history]
  }

  wasAnsweredIncorrectlyMostRecently (): boolean {
    if (this.history.length === 0) {
      return false
    }
    return !this.history[this.history.length - 1].correct
  }

  correctAnswerCount (): number {
    return this.history.filter(record => record.correct).length
  }

  prompt (inverted: boolean): string {
    return inverted ? this.answer : this.question
  }

  expectedAnswer (inverted: boolean): string {
    return inverted ? this.question : this.answer
  }
}
