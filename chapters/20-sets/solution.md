# Worked solution — Sets: uniqueness and ordering

[← Practice](practice.md) · [← Chapter](README.md)

Store the words apple, banana, apple, mango in a Set. Print unique words in insertion order.

**Source:** [UniqueFruits.java](solutions/UniqueFruits.java)

#### UniqueFruits.java

```java
import java.util.LinkedHashSet;
import java.util.Set;

public class UniqueFruits {
    public static void main(String[] args) {
        Set<String> fruits = new LinkedHashSet<>();
        fruits.add("apple");
        fruits.add("banana");
        fruits.add("apple");
        fruits.add("mango");
        System.out.println(fruits);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/UniqueFruits.java
java -cp out UniqueFruits
```

**Output:**

```text
[apple, banana, mango]
```

LinkedHashSet preserves the first appearance of every distinct word.

Now return to the challenge and try it independently.
