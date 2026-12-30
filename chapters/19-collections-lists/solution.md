# Worked solution — Collections framework and Lists

[← Practice](practice.md) · [← Chapter](README.md)

Start with scores 60, 80, 90. Remove the score 80 by value, add 75, and display the list.

**Source:** [ScoreList.java](solutions/ScoreList.java)

#### ScoreList.java

```java
import java.util.ArrayList;
import java.util.List;

public class ScoreList {
    public static void main(String[] args) {
        List<Integer> scores = new ArrayList<>();
        scores.add(60);
        scores.add(80);
        scores.add(90);
        scores.remove(Integer.valueOf(80));
        scores.add(75);
        System.out.println(scores);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/ScoreList.java
java -cp out ScoreList
```

**Output:**

```text
[60, 90, 75]
```

Using Integer.valueOf selects the object overload of remove.

Now return to the challenge and try it independently.
