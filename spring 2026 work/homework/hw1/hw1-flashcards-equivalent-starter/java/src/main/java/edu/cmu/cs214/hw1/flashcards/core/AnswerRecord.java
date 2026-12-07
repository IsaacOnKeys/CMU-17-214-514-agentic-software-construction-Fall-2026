package edu.cmu.cs214.hw1.flashcards.core;

/** Records the result of one attempt to answer a card. */
public final class AnswerRecord {
    private final String suppliedAnswer;
    private final boolean correct;

    /**
     * Creates an answer record.
     *
     * @param suppliedAnswer the answer supplied by the user
     * @param correct whether the supplied answer was correct
     */
    public AnswerRecord(String suppliedAnswer, boolean correct) {
        this.suppliedAnswer = suppliedAnswer;
        this.correct = correct;
    }

    /**
     * @return the answer supplied by the user
     */
    public String suppliedAnswer() {
        return suppliedAnswer;
    }

    /**
     * @return true if the supplied answer was correct
     */
    public boolean correct() {
        return correct;
    }
}
