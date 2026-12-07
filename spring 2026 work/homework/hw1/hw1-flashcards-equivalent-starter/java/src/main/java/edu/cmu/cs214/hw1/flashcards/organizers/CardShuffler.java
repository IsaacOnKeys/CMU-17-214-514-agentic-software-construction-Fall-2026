package edu.cmu.cs214.hw1.flashcards.organizers;

import edu.cmu.cs214.hw1.flashcards.core.Card;
import edu.cmu.cs214.hw1.flashcards.core.CardOrganizer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Random;

/** Randomly shuffles cards. */
public final class CardShuffler implements CardOrganizer {
    private final Random random;

    /** Creates a shuffler using a fresh random source. */
    public CardShuffler() {
        this(new Random());
    }

    /**
     * Creates a shuffler with an injected random source.
     *
     * @param random random source
     */
    public CardShuffler(Random random) {
        this.random = random;
    }

    @Override
    public List<Card> organize(List<Card> cards) {
        List<Card> result = new ArrayList<>(cards);
        Collections.shuffle(result, random);
        return result;
    }
}
