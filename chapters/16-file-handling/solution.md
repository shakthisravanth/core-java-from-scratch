# Worked solution — Reading and writing text files

[← Practice](practice.md) · [← Chapter](README.md)

Write a temporary text file containing three grocery names and display the number of lines.

**Source:** [GroceryCount.java](solutions/GroceryCount.java)

#### GroceryCount.java

```java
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
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/GroceryCount.java
java -cp out GroceryCount
```

**Output:**

```text
Items: 3
```

Count the lines in the small file. Later you will learn the List type returned by readAllLines.

Now return to the challenge and try it independently.
