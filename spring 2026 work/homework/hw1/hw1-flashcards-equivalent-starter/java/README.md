# Java Flashcards Starter

## Run tests

```bash
mvn test
```

## Run the hard-coded starter app

```bash
mvn package
java -jar target/flashcards-equivalent-starter-1.0.0-SNAPSHOT.jar
```

The starter entry point intentionally ignores command-line arguments and uses:

- `cards/sample.cards`
- random ordering
- one successful repetition
- non-inverted cards

Your assignment is to replace that hard-coded setup with real CLI parsing.
