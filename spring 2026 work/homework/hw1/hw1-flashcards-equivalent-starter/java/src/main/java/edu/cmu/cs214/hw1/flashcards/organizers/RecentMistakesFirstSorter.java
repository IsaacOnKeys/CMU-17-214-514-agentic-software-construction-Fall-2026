package edu.cmu.cs214.hw1.flashcards.organizers;

import edu.cmu.cs214.hw1.flashcards.core.Card;
import edu.cmu.cs214.hw1.flashcards.core.CardOrganizer;
import java.util.List;

/**
 * TODO: implement for the assignment.
 *
 * <p>Required behavior: cards answered incorrectly in the most recent round
 * should appear first, preserving relative order within the incorrect and
 * non-incorrect groups.</p>
 */
public final class RecentMistakesFirstSorter implements CardOrganizer {
    @Override
    public List<Card> organize(List<Card> cards) {
        throw new UnsupportedOperationException("implement RecentMistakesFirstSorter");
    }
}
