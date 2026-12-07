package edu.cmu.cs214.hw1.flashcards.io;

import edu.cmu.cs214.hw1.flashcards.core.Card;
import edu.cmu.cs214.hw1.flashcards.core.CardDeck;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/** Loads card decks from tab-separated text files. */
public final class CardLoader {
    private CardLoader() {
        throw new AssertionError("utility class");
    }

    /**
     * Loads cards from a UTF-8 text file.
     *
     * <p>Each nonblank, non-comment line must contain exactly one tab separating
     * question and answer.</p>
     *
     * @param path path to card file
     * @return loaded card deck
     * @throws IOException if the file cannot be read
     */
    public static CardDeck load(Path path) throws IOException {
        List<Card> cards = new ArrayList<>();
        List<String> lines = Files.readAllLines(path, StandardCharsets.UTF_8);
        for (int lineNumber = 1; lineNumber <= lines.size(); lineNumber++) {
            String line = lines.get(lineNumber - 1).trim();
            if (line.isEmpty() || line.startsWith("#")) {
                continue;
            }
            String[] parts = line.split("\\t", -1);
            if (parts.length != 2) {
                throw new IllegalArgumentException(
                        "invalid card file line " + lineNumber + ": expected question<TAB>answer");
            }
            cards.add(new Card(parts[0].trim(), parts[1].trim()));
        }
        return new CardDeck(cards);
    }
}
