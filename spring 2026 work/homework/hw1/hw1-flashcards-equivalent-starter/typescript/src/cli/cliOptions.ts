/** Supported card ordering choices for the command-line interface. */
export type CardOrder = 'random' | 'worst-first' | 'recent-mistakes-first'

/** Parsed command-line options for the flashcard application. */
export type CliOptions = Readonly<{
  cardFile?: string
  order: CardOrder
  repetitions?: number
  invertCards: boolean
  helpRequested: boolean
}>

/**
 * Parses command-line arguments.
 *
 * TODO: implement this function using an external npm CLI library, such as
 * commander, yargs, args, or a similar package. Do not hand-write a complete
 * parser.
 */
export function parseCliArgs (_args: readonly string[]): CliOptions {
  throw new Error('implement parseCliArgs')
}
