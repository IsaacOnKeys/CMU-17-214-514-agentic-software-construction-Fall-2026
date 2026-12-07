package edu.cmu.cs214.hw1.flashcards.io;

import static org.junit.jupiter.api.Assertions.assertEquals;

import edu.cmu.cs214.hw1.flashcards.core.CardDeck;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;

final class CardLoaderTest {
    @Test
    void loadsSampleCards() throws Exception {
        CardDeck deck = CardLoader.load(Path.of("cards/sample.cards"));
        assertEquals(4, deck.cards().size());
        assertEquals("What is encapsulation?", deck.cards().get(0).question());
    }
}
