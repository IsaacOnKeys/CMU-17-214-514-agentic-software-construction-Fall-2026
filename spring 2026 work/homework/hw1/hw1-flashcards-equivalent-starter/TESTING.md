# HW1-equivalent test scope

The assignment tests are intentionally focused on the two HW1 tasks:

- `RecentMistakesFirstSorter` / `newRecentMistakesFirstSorter`
- command-line option parsing

These tests are expected to fail in the starter state because the relevant implementation is incomplete.

## Java tests to satisfy

- `RecentMistakesFirstSorterTest`
  - cards missed in the most recent round appear first
  - ordering is stable within the missed and non-missed groups
  - cards with no answers are not treated as recent mistakes
  - cards that recovered after an earlier mistake are not treated as recent mistakes
  - the input list is not mutated

- `CliParserTest`
  - positional card file is parsed
  - default order is `random`
  - omitted `--repetitions` is represented as absent, meaning every card is presented once regardless of correctness
  - `--order recent-mistakes-first` is accepted
  - `--repetitions <num>` is accepted for positive numbers
  - `--invertCards` is accepted
  - `--help` is accepted without a card file
  - invalid order names are rejected
  - negative repetitions are rejected
  - missing card file is rejected unless `--help` is present

Run Java tests:

```bash
cd java
mvn test
```

## TypeScript tests to satisfy

- `recentMistakesFirstSorter.test.ts`
  - same organizer behavior as Java

- `cliOptions.test.ts`
  - same CLI parsing behavior as Java

Run TypeScript tests:

```bash
cd typescript
npm install
npm test
```

## Important design note

The official HW1 spec says that if `--repetitions` is not provided, every card is presented once regardless of correctness. In this starter, the original `FlashcardSession` is based on required correct answers, so you may need to adapt the entry point/session setup to preserve that default behavior while still supporting explicit repetitions.
