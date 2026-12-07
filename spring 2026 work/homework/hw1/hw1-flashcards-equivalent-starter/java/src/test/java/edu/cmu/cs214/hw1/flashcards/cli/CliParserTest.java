package edu.cmu.cs214.hw1.flashcards.cli;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.nio.file.Path;
import org.junit.jupiter.api.Test;

final class CliParserTest {
    @Test
    void parsesRequiredCardFileAndDefaults() {
        CliOptions options = CliParser.parse(new String[] {"cards/sample.cards"});

        assertEquals(Path.of("cards/sample.cards"), options.cardFile());
        assertEquals(CardOrder.RANDOM, options.order());
        assertTrue(options.repetitions().isEmpty());
        assertFalse(options.invertCards());
        assertFalse(options.helpRequested());
    }

    @Test
    void parsesAllSupportedOptionsTogether() {
        CliOptions options = CliParser.parse(new String[] {
                "cards/sample.cards",
                "--order", "recent-mistakes-first",
                "--repetitions", "3",
                "--invertCards"
        });

        assertEquals(Path.of("cards/sample.cards"), options.cardFile());
        assertEquals(CardOrder.RECENT_MISTAKES_FIRST, options.order());
        assertTrue(options.repetitions().isPresent());
        assertEquals(3, options.repetitions().getAsInt());
        assertTrue(options.invertCards());
        assertFalse(options.helpRequested());
    }

    @Test
    void parsesHelpWithoutRequiringCardFile() {
        CliOptions options = CliParser.parse(new String[] {"--help", "--order", "worst-first"});

        assertTrue(options.helpRequested());
    }

    @Test
    void rejectsUnknownOrder() {
        assertThrows(IllegalArgumentException.class, () ->
                CliParser.parse(new String[] {"cards/sample.cards", "--order", "alphabetical"}));
    }

    @Test
    void rejectsNegativeRepetitions() {
        assertThrows(IllegalArgumentException.class, () ->
                CliParser.parse(new String[] {"cards/sample.cards", "--repetitions", "-1"}));
    }

    @Test
    void rejectsMissingCardFileUnlessHelpWasRequested() {
        assertThrows(IllegalArgumentException.class, () ->
                CliParser.parse(new String[] {"--order", "random"}));
    }
}
