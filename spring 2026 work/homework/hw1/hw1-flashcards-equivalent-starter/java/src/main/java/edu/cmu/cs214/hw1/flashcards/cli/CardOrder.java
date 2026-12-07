package edu.cmu.cs214.hw1.flashcards.cli;

/** Supported card ordering choices for the command-line interface. */
public enum CardOrder {
    /** Random card order. */
    RANDOM("random"),
    /** Lowest historical correctness rate first. */
    WORST_FIRST("worst-first"),
    /** Cards missed in the most recent round first. */
    RECENT_MISTAKES_FIRST("recent-mistakes-first");

    private final String optionValue;

    CardOrder(String optionValue) {
        this.optionValue = optionValue;
    }

    /**
     * @return the command-line option string for this ordering
     */
    public String optionValue() {
        return optionValue;
    }
}
