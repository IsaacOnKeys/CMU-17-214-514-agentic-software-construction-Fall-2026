package edu.cmu.cs214.hw1.flashcards;

import edu.cmu.cs214.hw1.flashcards.core.CardDeck;
import edu.cmu.cs214.hw1.flashcards.core.FlashcardSession;
import edu.cmu.cs214.hw1.flashcards.io.CardLoader;
import edu.cmu.cs214.hw1.flashcards.organizers.CardShuffler;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.file.Path;

/** Starter entry point for the flashcard application. */
public final class Main {
    private Main() {
        throw new AssertionError("utility class");
    }

    /**
     * Runs the starter app.
     *
     * <p>This method is intentionally hard-coded. For the assignment, replace
     * this setup with command-line parsing using an external CLI library.</p>
     *
     * @param args currently ignored
     * @throws IOException if the card file or user input cannot be read
     */
    public static void main(String[] args) throws IOException {
        CardDeck deck = CardLoader.load(Path.of("cards/sample.cards"));
        FlashcardSession session = new FlashcardSession(
                deck,
                new CardShuffler(),
                1,
                false,
                new BufferedReader(new InputStreamReader(System.in)),
                System.out);
        session.run();
    }
}
