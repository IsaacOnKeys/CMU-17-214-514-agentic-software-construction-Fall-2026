# Self-Study Assignment: Flash Cards Equivalent

This assignment mirrors the public goals of CMU 17-214/514 Spring 2026 HW1 without using the protected official starter repository.

## Goal

Complete the same task once in Java and once in TypeScript.

You are given an existing flashcard system with a hard-coded entry point. Your job is to add one new organizer and expose the existing functionality through a command-line interface.

## Task 1: Implement recent-mistakes-first ordering

Add a new card organizer:

- Java: `RecentMistakesFirstSorter`
- TypeScript: `newRecentMistakesFirstSorter`

Behavior:

- Cards answered incorrectly in the most recent round appear first.
- Ordering is stable within both groups:
  - incorrect-last-round cards keep their relative order
  - all other cards keep their relative order
- If no cards were answered incorrectly in the most recent round, the ordering is unchanged.
- Do not add extra behavior.

## Task 2: Add a proper command-line interface

Currently the entry points are deliberately hard-coded:

- Java: `edu.cmu.cs214.hw1.flashcards.Main`
- TypeScript: `src/index.ts`

Replace the hard-coded setup with CLI parsing using an external library installed through Maven/npm.

Required interface:

```text
flashcard <card-file> [options]

Options:
  --help
      Show help and exit.

  --order <random|worst-first|recent-mistakes-first>
      Ordering to use. Default: random.

  --repetitions <num>
      Number of times each card must be answered successfully.
      If omitted, every card is presented once regardless of correctness.
      Reject negative numbers and non-integers.

  --invertCards
      Prompt with the card answer and require the original question.
```

Rules:

- The positional card-file argument should be required unless `--help` is present.
- Invalid options should produce a useful error and a nonzero exit code.
- `--help` with any other options should show help and exit.
- Any valid combination of options should work.
- Do not copy CLI-library source code into this repo.
- Add the library as a package-manager dependency.

## Suggested libraries

Java:

- picocli
- Apache Commons CLI
- jopt-simple

TypeScript:

- commander
- yargs
- args

## Quality requirements

- Keep model/core code independent of command-line parsing.
- Program against `CardOrganizer`, not concrete organizer classes where possible.
- Add tests for recent-mistakes-first ordering.
- Add at least a small validation strategy for command-line parsing.
- Keep commits cohesive and messages specific.

## Commands

Java:

```bash
cd java
mvn test
mvn package
```

TypeScript:

```bash
cd typescript
npm install
npm run build
npm test
```


## Tests

See `TESTING.md` for the assignment-level tests added to this starter. These tests are expected to fail until the TODO assignment work is implemented.
