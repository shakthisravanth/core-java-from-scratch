# Worked solution — Mini project: Student Registry

[← Practice](practice.md) · [← Chapter](README.md)

Build a simple library issue queue. Keep pending book names in a Queue, and processed unique books in a Set. Process all jobs in order; report the number of distinct book titles.

**Source:** [LibraryIssueQueue.java](solutions/LibraryIssueQueue.java)

#### LibraryIssueQueue.java

```java
import java.util.ArrayDeque;
import java.util.HashSet;
import java.util.Queue;
import java.util.Set;

public class LibraryIssueQueue {
    public static void main(String[] args) {
        Queue<String> pending = new ArrayDeque<>();
        Set<String> distinct = new HashSet<>();
        pending.offer("Java");
        pending.offer("DSA");
        pending.offer("Java");

        while (!pending.isEmpty()) {
            String book = pending.poll();
            distinct.add(book);
            System.out.println("Issued: " + book);
        }
        System.out.println("Distinct titles: " + distinct.size());
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/LibraryIssueQueue.java
java -cp out LibraryIssueQueue
```

**Output:**

```text
Issued: Java
Issued: DSA
Issued: Java
Distinct titles: 2
```

The Queue keeps processing order; Set tracks unique titles. Choose the structure for the operation, not because it is familiar.

Now return to the challenge and try it independently.
