# Worked solution — Iterators, sorting and choosing a collection

[← Practice](practice.md) · [← Chapter](README.md)

Sort marks 78, 45, 90, 60 in descending order using a Comparator.

**Source:** [DescendingScores.java](solutions/DescendingScores.java)

#### DescendingScores.java

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

public class DescendingScores {
    public static void main(String[] args) {
        List<Integer> marks = new ArrayList<>(Arrays.asList(78, 45, 90, 60));
        Collections.sort(marks, Collections.reverseOrder());
        System.out.println(marks);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/DescendingScores.java
java -cp out DescendingScores
```

**Output:**

```text
[90, 78, 60, 45]
```

Collections.reverseOrder supplies a Comparator that reverses natural ordering.

Now return to the challenge and try it independently.
