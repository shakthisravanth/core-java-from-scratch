# Worked solution — Queue, Deque and PriorityQueue

[← Practice](practice.md) · [← Chapter](README.md)

Create a print queue with Report, Resume and Invoice. Print each job in arrival order until the queue is empty.

**Source:** [PrintQueue.java](solutions/PrintQueue.java)

#### PrintQueue.java

```java
import java.util.ArrayDeque;
import java.util.Queue;

public class PrintQueue {
    public static void main(String[] args) {
        Queue<String> jobs = new ArrayDeque<>();
        jobs.offer("Report");
        jobs.offer("Resume");
        jobs.offer("Invoice");
        while (!jobs.isEmpty()) {
            System.out.println("Printing " + jobs.poll());
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/PrintQueue.java
java -cp out PrintQueue
```

**Output:**

```text
Printing Report
Printing Resume
Printing Invoice
```

Use poll inside a loop to process each waiting job in FIFO order.

Now return to the challenge and try it independently.
