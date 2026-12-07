package edu.cmu.cs214.hw1.flashcards.cli;

/** Parses command-line arguments for the flashcard application. */
public final class CliParser {
    private CliParser() {
        throw new AssertionError("utility class");
    }

    /**
     * Parses command-line arguments.
     *
     * <p>TODO: implement this method using an external CLI library from Maven
     * Central, such as Apache Commons CLI, picocli, jopt-simple, or a similar
     * library. Do not hand-write a complete parser.</p>
     *
     * @param args command-line arguments excluding the program name
     * @return parsed options
     * @throws IllegalArgumentException if arguments are invalid
     */
    public static CliOptions parse(String[] args) {
        throw new UnsupportedOperationException("implement CliParser.parse");
    }
}
