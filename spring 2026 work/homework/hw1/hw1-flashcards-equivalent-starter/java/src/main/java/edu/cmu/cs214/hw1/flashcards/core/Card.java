package edu.cmu.cs214.hw1.flashcards.core;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Objects;

/** A flash card with a prompt, an answer, and answer history. */
public final class Card {
    private final String question;
    private final String answer;
    private final List<AnswerRecord> answerHistory = new ArrayList<>();

    /**
     * Creates a card.
     *
     * @param question the prompt shown to the user
     * @param answer the correct answer for the prompt
     */
    public Card(String question, String answer) {
        this.question = requireNonBlank(question, "question");
        this.answer = requireNonBlank(answer, "answer");
    }

    /**
     * @return the card question
     */
    public String question() {
        return question;
    }

    /**
     * @return the card answer
     */
    public String answer() {
        return answer;
    }

    /**
     * Records one answer attempt.
     *
     * @param suppliedAnswer the answer supplied by the user
     * @param correct whether the answer was correct
     */
    public void recordAnswer(String suppliedAnswer, boolean correct) {
        answerHistory.add(new AnswerRecord(Objects.requireNonNull(suppliedAnswer), correct));
    }

    /**
     * @return immutable answer history, oldest first
     */
    public List<AnswerRecord> answerHistory() {
        return Collections.unmodifiableList(answerHistory);
    }

    /**
     * @return true if the most recent answer was incorrect
     */
    public boolean wasAnsweredIncorrectlyMostRecently() {
        if (answerHistory.isEmpty()) {
            return false;
        }
        return !answerHistory.get(answerHistory.size() - 1).correct();
    }

    /**
     * @return the number of correct answers recorded for this card
     */
    public int correctAnswerCount() {
        int count = 0;
        for (AnswerRecord record : answerHistory) {
            if (record.correct()) {
                count += 1;
            }
        }
        return count;
    }

    /**
     * Returns the prompt shown to the user.
     *
     * @param inverted whether question and answer should be swapped
     * @return prompt text
     */
    public String prompt(boolean inverted) {
        return inverted ? answer : question;
    }

    /**
     * Returns the expected answer.
     *
     * @param inverted whether question and answer should be swapped
     * @return expected answer text
     */
    public String expectedAnswer(boolean inverted) {
        return inverted ? question : answer;
    }

    private static String requireNonBlank(String value, String fieldName) {
        Objects.requireNonNull(value, fieldName);
        if (value.isBlank()) {
            throw new IllegalArgumentException(fieldName + " must not be blank");
        }
        return value;
    }
}
