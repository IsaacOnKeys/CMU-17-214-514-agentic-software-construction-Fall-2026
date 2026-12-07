package edu.cmu.cs214.hw1.flashcards.core;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Objects;

/** A collection of flash cards. */
public final class CardDeck {
    private final List<Card> cards;

    /**
     * Creates a deck from cards.
     *
     * @param cards cards in initial deck order
     */
    public CardDeck(List<Card> cards) {
        Objects.requireNonNull(cards);
        if (cards.isEmpty()) {
            throw new IllegalArgumentException("deck must contain at least one card");
        }
        this.cards = new ArrayList<>(cards);
    }

    /**
     * @return immutable list of cards in deck order
     */
    public List<Card> cards() {
        return Collections.unmodifiableList(cards);
    }
}
