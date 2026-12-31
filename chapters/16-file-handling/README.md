# 16. Reading and writing text files

[← Exception handling](../15-exceptions/README.md) · [Course index](../../README.md) · [Multithreading fundamentals →](../17-threads/README.md)

## Let's understand it first

Attendance may be useful during class, but after closing the application we still need the data. A file stores information outside the running program. Java can read and write text files.

<!-- course-visual:start -->
**Predict before watching.** What happens to the file after reading?

<details>
<summary>Watch AttendanceFile.java step by step</summary>

![Files.write stores Anu and Ravi; Files.readAllBytes reads them back, and finally deletes the temporary file.](../../assets/diagrams/16-file-handling.svg)

Files.write stores Anu and Ravi; Files.readAllBytes reads them back, and finally deletes the temporary file.

</details>

[Open the offline player file](../../docs/index.html#AttendanceFile) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Streams, files and cleanup

Data stored in a text file can be read as text. Use java.nio.file.Files with Path for common file operations. For streaming many lines, a BufferedReader can read a line at a time.

Reading and writing may fail for reasons beyond the program's control, such as a missing file or insufficient permission. Many file operations throw IOException, a checked exception.

A try-with-resources block closes a resource that implements AutoCloseable, even when an exception occurs. Always choose a character encoding explicitly when text may contain non-ASCII characters; UTF-8 is suitable for these examples.

The examples create a temporary file, so they do not overwrite your personal files. A real app may choose a permanent file path and decide whether to overwrite or append.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: AttendanceFile

**Source:** [AttendanceFile.java](examples/AttendanceFile.java)

#### AttendanceFile.java

```java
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
```

**Run from this chapter's folder:**

```bash
javac -d out examples/AttendanceFile.java
java -cp out AttendanceFile
```

**Output:**

```text
Anu
Ravi
```

createTempFile creates a safe temporary file. Files.write saves bytes and Files.readAllBytes reads them back. The finally block deletes the temporary file.

### Example 2: ReadLines

**Source:** [ReadLines.java](examples/ReadLines.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** When does the reader close?

<details>
<summary>Watch ReadLines.java step by step</summary>

![The cursor reads Anu then Ravi. At EOF, readLine returns null; the reader closes and the temporary file is deleted.](../../assets/diagrams/16-file-handling-example-2.svg)

The cursor reads Anu then Ravi. At EOF, readLine returns null; the reader closes and the temporary file is deleted.

</details>

[Open the offline player file](../../docs/index.html#ReadLines) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### ReadLines.java

```java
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
```

**Run from this chapter's folder:**

```bash
javac -d out examples/ReadLines.java
java -cp out ReadLines
```

**Output:**

```text
Student: Anu
Student: Ravi
```

readLine returns the line without its line separator, or null at end of file. The reader is closed automatically before temporary-file cleanup.

## A common mistake

Files.readAllBytes is convenient for small files but can be unsuitable for very large files. Use streaming for large data. Never assume a relative path is the file you intended: it resolves relative to the running process's working directory.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Why close a reader?</summary>

It releases resource handles.

</details>

<details>
<summary>What is the purpose of throws IOException?</summary>

It declares that the checked exception may propagate to the caller.

</details>

---

[← Exception handling](../15-exceptions/README.md) · [Course index](../../README.md) · [Multithreading fundamentals →](../17-threads/README.md)
