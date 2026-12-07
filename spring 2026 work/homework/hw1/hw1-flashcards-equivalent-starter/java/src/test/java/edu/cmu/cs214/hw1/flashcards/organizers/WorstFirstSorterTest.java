package edu.cmu.cs214.hw1.flashcards.organizers;

import static org.junit.jupiter.api.Assertions.assertEquals;

import edu.cmu.cs214.hw1.flashcards.core.Card;
import java.util.List;
import org.junit.jupiter.api.Test;

final class WorstFirstSorterTest {
    @Test
    void putsLowerCorrectnessRateFirst() {
        Card good = new Card("good", "answer");
        good.recordAnswer("answer", true);
        good.recordAnswer("answer", true);

        Card bad = new Card("bad", "answer");
        bad.recordAnswer("wrong", false);
        bad.recordAnswer("answer", true);

        List<Card> ordered = new WorstFirstSorter().organize(List.of(good, bad));
        assertEquals(List.of(bad, good), ordered);
    }
}
