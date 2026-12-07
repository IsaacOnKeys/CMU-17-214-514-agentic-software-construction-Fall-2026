package edu.cmu.cs214.hw1.flashcards.cli;

import java.nio.file.Path;
import java.util.OptionalInt;

/** Parsed command-line options for the flashcard application. */
public record CliOptions(
        Path cardFile,
        CardOrder order,
        OptionalInt repetitions,
        boolean invertCards,
        boolean helpRequested) {
}
