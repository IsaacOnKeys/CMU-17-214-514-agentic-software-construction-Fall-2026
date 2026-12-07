package hudson;

import static org.junit.jupiter.api.Assertions.*;

import java.io.IOException;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** Reconstructed assessor checks; not recovered CMU tests.
 * Pins raw content, encoding, writer ownership, missing-file and delete behavior.
 * Does not establish complete XStream security or subsystem behavior preservation.
 */
class ReconstructedXmlFileAcceptanceTest {
    @TempDir Path temp;

    @Test void rawContentAndCallerWriterArePreserved() throws IOException {
        String content = "<?xml version='1.0' encoding='UTF-8'?><value>café</value>";
        Path path = temp.resolve("value.xml");
        Files.writeString(path, content, StandardCharsets.UTF_8);
        XmlFile xml = new XmlFile(path.toFile());
        assertEquals(content, xml.asString());
        class OwnedWriter extends StringWriter {
            boolean closed;
            @Override public void close() { closed = true; }
        }
        OwnedWriter output = new OwnedWriter();
        xml.writeRawTo(output);
        assertFalse(output.closed);
        assertEquals(content, output.toString());
    }

    @Test void existenceAndMissingReadReflectTheFile() throws IOException {
        Path path = temp.resolve("missing.xml");
        XmlFile xml = new XmlFile(path.toFile());
        assertEquals(path.toFile(), xml.getFile());
        assertFalse(xml.exists());
        assertThrows(IOException.class, xml::readRaw);
        Files.writeString(path, "<value/>");
        assertTrue(xml.exists());
        xml.delete();
        assertFalse(Files.exists(path));
    }
}
