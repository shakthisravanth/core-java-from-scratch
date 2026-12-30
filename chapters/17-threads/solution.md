# Worked solution — Multithreading fundamentals

[← Practice](practice.md) · [← Chapter](README.md)

Start a worker that prints Report generated. Wait for it to finish and then print Report sent.

**Source:** [ReportTask.java](solutions/ReportTask.java)

#### ReportTask.java

```java
public class ReportTask {
    public static void main(String[] args) throws InterruptedException {
        Runnable report = new Runnable() {
            public void run() {
                System.out.println("Report generated");
            }
        };
        Thread worker = new Thread(report);
        worker.start();
        worker.join();
        System.out.println("Report sent");
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/ReportTask.java
java -cp out ReportTask
```

**Output:**

```text
Report generated
Report sent
```

The anonymous Runnable supplies the task. Waiting with join ensures the two messages appear in the intended order.

Now return to the challenge and try it independently.
