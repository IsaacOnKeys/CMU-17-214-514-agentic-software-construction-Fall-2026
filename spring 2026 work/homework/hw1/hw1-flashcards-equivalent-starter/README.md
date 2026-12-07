# HW1 Equivalent Starter: Flash Cards

This is an original, teaching-equivalent starter repository for CMU 17-214/514 Spring 2026 Homework 1: Flash Cards.

It is **not** CMU's official starter code. It is designed to support the same kind of work described by the public HW1 handout:

- Java and TypeScript implementations
- a working text flashcard app
- card organizers
- file-loaded decks
- hard-coded entry points that should be converted into proper command-line interfaces
- a missing `RecentMistakesFirstSorter` / `newRecentMistakesFirstSorter` for you to implement

## Layout

```text
hw1-flashcards-equivalent-starter/
├─ java/          # Maven Java implementation
├─ typescript/    # TypeScript/npm implementation
├─ ASSIGNMENT.md  # self-study assignment instructions
└─ .github/       # CI workflow for both implementations
```

## What already works

Both implementations already include:

- `Card`
- `CardDeck`
- `CardOrganizer`
- random ordering
- worst-first ordering
- file loading from a tab-separated card file
- repetition-based study sessions
- inverted prompt/answer mode support
- a simple interactive text UI

## What you should implement

Do **not** treat this starter as finished homework. Your work is to:

1. Implement the recent-mistakes-first organizer in both languages.
2. Replace the hard-coded entry points with real CLI parsing in both languages.
3. Use an external CLI library through Maven/npm.
4. Keep the design clean and interface-oriented.
5. Add focused tests for your new behavior.

See `ASSIGNMENT.md`.


## Tests

See `TESTING.md` for the assignment-level tests added to this starter. These tests are expected to fail until the TODO assignment work is implemented.
