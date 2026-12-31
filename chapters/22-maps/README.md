# 22. Maps: key-value pairs and frequency

[← Queue, Deque and PriorityQueue](../21-queues-deques/README.md) · [Course index](../../README.md) · [Iterators, sorting and choosing a collection →](../23-iterate-and-sort/README.md)

## Let's understand it first

A college needs to find a student's name using their unique roll number. If you search every name in a long list each time, that is unnecessary work. A Map lets you associate a key with a value.

<!-- course-visual:start -->
**Predict before watching.** What happens when a roll number is used again?

<details>
<summary>Watch RollNumberDirectory.java step by step</summary>

![put(102, Ravindra) replaces Ravi at the same key; lookups retrieve the current values; size stays 2.](../../assets/diagrams/22-maps.svg)

put(102, Ravindra) replaces Ravi at the same key; lookups retrieve the current values; size stays 2.

</details>

[Open the offline player file](../../docs/index.html#RollNumberDirectory) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Think in key → value pairs

A Map stores associations. Keys must be unique but values can repeat. put adds a key/value pair or replaces the old value for an existing key. get retrieves the associated value.

| Method | Purpose |
| --- | --- |
| put(key, value) | Store or replace |
| get(key) | Retrieve value or null if absent |
| getOrDefault(key, defaultValue) | Retrieve or return the supplied default for an absent key |
| containsKey(key) | Check existence |
| remove(key) | Remove association |
| keySet(), values(), entrySet() | Views of keys, values or key-value entries |
| size(), isEmpty() | Size and emptiness |

HashMap has no guaranteed iteration order. LinkedHashMap preserves insertion order in its usual configuration. TreeMap sorts by keys. Choose a Map based on your ordering needs.

### Frequency counting

If you see a word again, increase its previous count by one. If it has not appeared, treat its count as zero. Map makes this pattern simple: count.put(word, count.getOrDefault(word, 0) + 1).

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: RollNumberDirectory

**Source:** [RollNumberDirectory.java](examples/RollNumberDirectory.java)

#### RollNumberDirectory.java

```java
import java.util.HashMap;
import java.util.Map;

public class RollNumberDirectory {
    public static void main(String[] args) {
        Map<Integer, String> students = new HashMap<>();
        students.put(101, "Anu");
        students.put(102, "Ravi");
        students.put(102, "Ravindra");
        System.out.println(students.get(101));
        System.out.println(students.get(102));
        System.out.println(students.containsKey(105));
        System.out.println(students.size());
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/RollNumberDirectory.java
java -cp out RollNumberDirectory
```

**Output:**

```text
Anu
Ravindra
false
2
```

102 already exists, so put updates its value instead of creating another key. We deliberately access individual values rather than assuming HashMap order.

### Example 2: WordFrequency

**Source:** [WordFrequency.java](examples/WordFrequency.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which word causes an existing count to increase?

<details>
<summary>Watch WordFrequency.java step by step</summary>

![java appears twice; python and sql appear once. LinkedHashMap keeps first-insertion order.](../../assets/diagrams/22-maps-example-2.svg)

java appears twice; python and sql appear once. LinkedHashMap keeps first-insertion order.

</details>

[Open the offline player file](../../docs/index.html#WordFrequency) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### WordFrequency.java

```java
import java.util.LinkedHashMap;
import java.util.Map;

public class WordFrequency {
    public static void main(String[] args) {
        String[] words = {"java", "python", "java", "sql"};
        Map<String, Integer> count = new LinkedHashMap<>();
        for (String word : words) {
            int old = count.getOrDefault(word, 0);
            count.put(word, old + 1);
        }
        for (Map.Entry<String, Integer> entry : count.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/WordFrequency.java
java -cp out WordFrequency
```

**Output:**

```text
java: 2
python: 1
sql: 1
```

The first time java appears its old count is 0. The next time it appears its old count is 1. LinkedHashMap makes the first-appearance order predictable.

## A common mistake

Map is not a List and has no positional get(index) operation unless its key type happens to be Integer. A missing key generally returns null; a null value may also be stored by some implementations, so containsKey can be important. Do not depend on HashMap order.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Can two keys have the same value?</summary>

Yes.

</details>

<details>
<summary>What happens when you put an existing key?</summary>

Its value is replaced.

</details>

---

[← Queue, Deque and PriorityQueue](../21-queues-deques/README.md) · [Course index](../../README.md) · [Iterators, sorting and choosing a collection →](../23-iterate-and-sort/README.md)
