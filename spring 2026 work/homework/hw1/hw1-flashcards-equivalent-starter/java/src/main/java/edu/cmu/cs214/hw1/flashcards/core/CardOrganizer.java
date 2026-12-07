package edu.cmu.cs214.hw1.flashcards.core;

import java.util.List;

/** Chooses an order for studying cards. */
public interface CardOrganizer {
    /**
     * Reorders the supplied cards.
     *
     * <p>Implementations should not mutate the supplied list.</p>
     *
     * @param cards cards to organize
     * @return organized cards
     */
    List<Card> organize(List<Card> cards);
}
