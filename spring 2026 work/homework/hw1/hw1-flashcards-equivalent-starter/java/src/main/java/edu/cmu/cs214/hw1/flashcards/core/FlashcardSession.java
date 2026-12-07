package edu.cmu.cs214.hw1.flashcards.core;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.PrintStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

/** Runs a text-based flashcard session. */
public final class FlashcardSession {
    private final CardDeck deck;
    private final CardOrganizer organizer;
    private final int requiredCorrectAnswers;
    private final boolean inverted;
    private final BufferedReader input;
    private final PrintStream output;

    /**
     * Creates a session.
     *
     * @param deck cards to study
     * @param organizer ordering strategy
     * @param requiredCorrectAnswers required number of correct answers per card
     * @param inverted whether to prompt with answers instead of questions
     * @param input source of user input
     * @param output destination for prompts and feedback
     */
    public FlashcardSession(
            CardDeck deck,
            CardOrganizer organizer,
            int requiredCorrectAnswers,
            boolean inverted,
            BufferedReader input,
            PrintStream output) {
        if (requiredCorrectAnswers < 1) {
            throw new IllegalArgumentException("requiredCorrectAnswers must be at least 1");
        }
        this.deck = Objects.requireNonNull(deck);
        this.organizer = Objects.requireNonNull(organizer);
        this.requiredCorrectAnswers = requiredCorrectAnswers;
        this.inverted = inverted;
        this.input = Objects.requireNonNull(input);
        this.output = Objects.requireNonNull(output);
    }

    /**
     * Runs the session until every card has enough correct answers or input ends.
     *
     * @throws IOException if user input cannot be read
     */
    public void run() throws IOException {
        List<Card> remaining = new ArrayList<>(deck.cards());
        while (!remaining.isEmpty()) {
            List<Card> round = organizer.organize(remaining);
            for (Card card : round) {
                output.println("Q: " + card.prompt(inverted));
                output.print("A: ");
                String supplied = input.readLine();
                if (supplied == null) {
                    output.println();
                    output.println("Input ended. Session stopped.");
                    return;
                }
                boolean correct = card.expectedAnswer(inverted).equalsIgnoreCase(supplied.trim());
                card.recordAnswer(supplied, correct);
                output.println(correct ? "Correct." : "Incorrect. Expected: " + card.expectedAnswer(inverted));
            }
            remaining = remaining.stream()
                    .filter(card -> card.correctAnswerCount() < requiredCorrectAnswers)
                    .toList();
        }
        output.println("Done.");
    }
}
