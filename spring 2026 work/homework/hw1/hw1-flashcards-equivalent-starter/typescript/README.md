# TypeScript Flashcards Starter

## Install and build

```bash
npm install
npm run build
npm test
```

## Run the hard-coded starter app

```bash
npm run build
node dist/src/index.js
```

The starter entry point intentionally ignores command-line arguments and uses:

- `cards/sample.cards`
- random ordering
- one successful repetition
- non-inverted cards

Your assignment is to replace that hard-coded setup with real CLI parsing.
