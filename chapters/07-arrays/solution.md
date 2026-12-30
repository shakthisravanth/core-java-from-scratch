# Worked solution — Arrays: storing several values under one name

[← Practice](practice.md) · [← Chapter](README.md)

Count how many students passed when the marks are 30, 40, 78, 25, 90 and the pass mark is 40.

**Source:** [PassCount.java](solutions/PassCount.java)

#### PassCount.java

```java
public class PassCount {
    public static void main(String[] args) {
        int[] marks = {30, 40, 78, 25, 90};
        int passed = 0;
        for (int mark : marks) {
            if (mark >= 40) passed++;
        }
        System.out.println("Passed: " + passed);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/PassCount.java
java -cp out PassCount
```

**Output:**

```text
Passed: 3
```

Each element is compared once. Only 40, 78 and 90 increase the counter.

Now return to the challenge and try it independently.
