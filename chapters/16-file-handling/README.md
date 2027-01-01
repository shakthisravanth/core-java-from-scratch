# 16. Reading and writing text files

[← Previous](../15-exceptions/README.md) · [All chapters](../../README.md) · [Next →](../17-threads/README.md)

**Your goal** — Track a file from creation through reading and cleanup.

## The problem

Attendance may be useful during class, but after closing the application we still need the data. A file stores information outside the running program. Java can read and write text files.

### Streams, files and cleanup

Data stored in a text file can be read as text. Use java.nio.file.Files with Path for common file operations. For streaming many lines, a BufferedReader can read a line at a time.

Reading and writing may fail for reasons beyond the program's control, such as a missing file or insufficient permission. Many file operations throw IOException, a checked exception.

A try-with-resources block closes a resource that implements AutoCloseable, even when an exception occurs. Always choose a character encoding explicitly when text may contain non-ASCII characters; UTF-8 is suitable for these examples.

The examples create a temporary file, so they do not overwrite your personal files. A real app may choose a permanent file path and decide whether to overwrite or append.

---

## When is the file safe to remove?

A Path identifies a location. Writing text converts characters into bytes using an encoding. Reading with the same encoding reconstructs the characters. UTF-8 makes this choice explicit and keeps names with accents readable.

A buffered reader returns one line at a time. An empty string represents a blank line, while null means the reader reached the end. A try-with-resources block closes the reader when control leaves the block. The outer finally then removes the temporary file, so the example can be repeated.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/16-file-handling`, use the shorter commands under **Run it**.

### Example 1: AttendanceFile

[AttendanceFile.java](examples/AttendanceFile.java)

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

<!-- course-visual:start -->
**Predict before watching.** What happens to the file after reading?

[**Play AttendanceFile.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AttendanceFile)

<details>
<summary>Watch the repeating diagram</summary>

![Files.write stores Anu and Ravi; Files.readAllBytes reads them back, and finally deletes the temporary file.](../../assets/diagrams/16-file-handling.svg)

Files.write stores Anu and Ravi; Files.readAllBytes reads them back, and finally deletes the temporary file.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create a temporary text file with a platform-generated name.
2. Encode the text as UTF-8 and write the two lines to the file.
3. Read the file bytes and decode them back into a String.
4. The stored newline characters produce two console lines.
5. finally deletes the temporary file after the read completes.

</details>
<!-- course-visual:end -->

**Run it**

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

[ReadLines.java](examples/ReadLines.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** When does the reader close?

[**Play ReadLines.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ReadLines)

<details>
<summary>Watch the repeating diagram</summary>

![The cursor reads Anu then Ravi. At EOF, readLine returns null; the reader closes and the temporary file is deleted.](../../assets/diagrams/16-file-handling-example-2.svg)

The cursor reads Anu then Ravi. At EOF, readLine returns null; the reader closes and the temporary file is deleted.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Open a reader for the temporary file in a try-with-resources block.
2. Read the first line, Anu; it is not null.
3. Print the returned line with the prefix.
4. Move to the next line and read Ravi.
5. Print the second student's name.
6. At end-of-file, readLine returns null and the loop exits.
7. The reader has closed; finally deletes the temporary file.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

Why does a loop that calls readLine twice per iteration skip names?

<details>
<summary>Check your reasoning</summary>

Each call consumes a line. Store the result of the first call and use that value for both the test and the processing.

</details>

### A common mistake

Files.readAllBytes is convenient for small files but can be unsuitable for very large files. Use streaming for large data. Never assume a relative path is the file you intended: it resolves relative to the running process's working directory.

## Try it and check

Draw the file’s lifecycle from its creation through writing, reading, closing, and deletion. Try an empty file in the counting exercise and expect zero lines. Then try reading a missing file and explain how the error path differs from successfully reading an empty file.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../15-exceptions/README.md) · [All chapters](../../README.md) · [Next →](../17-threads/README.md)
