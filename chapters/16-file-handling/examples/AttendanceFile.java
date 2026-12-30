import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.charset.StandardCharsets;
import java.io.IOException;

public class AttendanceFile {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("attendance", ".txt");
        try {
            Files.write(file, "Anu\nRavi\n".getBytes(StandardCharsets.UTF_8));
            String text = new String(Files.readAllBytes(file), StandardCharsets.UTF_8);
            System.out.print(text);
        } finally {
            Files.deleteIfExists(file);
        }
    }
}
