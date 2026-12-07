package edu.cmu.cs214.hw1.flashcards.organizers;

import static org.junit.jupiter.api.Assertions.assertEquals;

import edu.cmu.cs214.hw1.flashcards.core.Card;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

final class RecentMistakesFirstSorterTest {
    @Test
    void putsCardsMissedMostRecentlyFirstAndPreservesRelativeOrderWithinGroups() {
        Card correct = new Card("correct", "answer");
        correct.recordAnswer("answer", true);

        Card recentMistakeOne = new Card("recent mistake one", "answer");
        recentMistakeOne.recordAnswer("wrong", false);

        Card neverAnswered = new Card("never answered", "answer");

        Card recentMistakeTwo = new Card("recent mistake two", "answer");
        recentMistakeTwo.recordAnswer("wrong", false);

        Card recovered = new Card("recovered", "answer");
        recovered.recordAnswer("wrong", false);
        recovered.recordAnswer("answer", true);

        List<Card> input = List.of(correct, recentMistakeOne, neverAnswered, recentMistakeTwo, recovered);
        List<Card> ordered = new RecentMistakesFirstSorter().organize(input);

        assertEquals(
                List.of(recentMistakeOne, recentMistakeTwo, correct, neverAnswered, recovered),
                ordered);
    }

    @Test
    void leavesOrderUnchangedWhenThereAreNoRecentMistakes() {
        Card first = new Card("first", "answer");
        first.recordAnswer("answer", true);

        Card second = new Card("second", "answer");

        Card third = new Card("third", "answer");
        third.recordAnswer("wrong", false);
        third.recordAnswer("answer", true);

        List<Card> input = List.of(first, second, third);
        List<Card> ordered = new RecentMistakesFirstSorter().organize(input);

        assertEquals(input, ordered);
    }

    @Test
    void doesNotMutateInputList() {
        Card first = new Card("first", "answer");
        Card second = new Card("second", "answer");
        second.recordAnswer("wrong", false);
        List<Card> input = new ArrayList<>(List.of(first, second));

        new RecentMistakesFirstSorter().organize(input);

        assertEquals(List.of(first, second), input);
    }
}
