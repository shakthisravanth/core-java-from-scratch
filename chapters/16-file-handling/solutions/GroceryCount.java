import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

public class GroceryCount {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("groceries", ".txt");
        try {
            Files.write(file, Arrays.asList("Rice", "Milk", "Tea"), StandardCharsets.UTF_8);
            System.out.println("Items: " + Files.readAllLines(file, StandardCharsets.UTF_8).size());
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
