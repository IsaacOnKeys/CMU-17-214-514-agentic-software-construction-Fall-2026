package edu.cmu.cs214.hw1.flashcards.organizers;

import edu.cmu.cs214.hw1.flashcards.core.AnswerRecord;
import edu.cmu.cs214.hw1.flashcards.core.Card;
import edu.cmu.cs214.hw1.flashcards.core.CardOrganizer;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

/** Orders cards with the lowest historical correctness rate first. */
public final class WorstFirstSorter implements CardOrganizer {
    @Override
    public List<Card> organize(List<Card> cards) {
        List<Card> result = new ArrayList<>(cards);
        result.sort(Comparator.comparingDouble(WorstFirstSorter::correctnessRate));
        return result;
    }

    private static double correctnessRate(Card card) {
        if (card.answerHistory().isEmpty()) {
            return 0.0;
        }
        int correct = 0;
        for (AnswerRecord record : card.answerHistory()) {
            if (record.correct()) {
                correct += 1;
            }
        }
        return (double) correct / card.answerHistory().size();
    }
}
