import java.io.BufferedReader;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

public class ReadLines {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("students", ".txt");
        try {
            Files.write(file, Arrays.asList("Anu", "Ravi"), StandardCharsets.UTF_8);
            try (BufferedReader br = Files.newBufferedReader(file, StandardCharsets.UTF_8)) {
                String line;
                while ((line = br.readLine()) != null) {
                    System.out.println("Student: " + line);
                }
            }
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
