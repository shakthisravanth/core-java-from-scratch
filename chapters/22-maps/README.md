# 22. Maps: key-value pairs and frequency

[← Previous](../21-queues-deques/README.md) · [All chapters](../../README.md) · [Next →](../23-iterate-and-sort/README.md)

**Your goal** — Use a map to update a value without duplicating a key.

## The problem

A college needs to find a student's name using their unique roll number. If you search every name in a long list each time, that is unnecessary work. A Map lets you associate a key with a value.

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

## How does a frequency table grow?

Read java, python and java in order. The first lookup for java uses the default count 0. Add one and store 1. The second occurrence reads 1, calculates 2 and replaces the earlier count. There are two keys and three observations.

A HashMap depends on stable equality and hash codes for keys. Changing a field involved in a key’s hash can make an existing entry difficult to find. A LinkedHashMap is useful when the report should follow the order in which each key first appeared.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/22-maps`, use the shorter commands under **Run it**.

### Example 1: RollNumberDirectory

[RollNumberDirectory.java](examples/RollNumberDirectory.java)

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

<!-- course-visual:start -->
**Predict before watching.** What happens when a roll number is used again?

[**Play RollNumberDirectory.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#RollNumberDirectory)

<details>
<summary>Watch the repeating diagram</summary>

![put(102, Ravindra) replaces Ravi at the same key; lookups retrieve the current values; size stays 2.](../../assets/diagrams/22-maps.svg)

put(102, Ravindra) replaces Ravi at the same key; lookups retrieve the current values; size stays 2.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Associate key 101 with value Anu.
2. Create a second mapping for key 102.
3. Key 102 is already present. Replace its value, not the key.
4. Look up key 101 and retrieve Anu.
5. Look up key 102 and retrieve the replacement value.
6. No mapping has key 105, so containsKey returns false.
7. There are only two unique keys in the map.

</details>
<!-- course-visual:end -->

**Run it**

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

[WordFrequency.java](examples/WordFrequency.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Which word causes an existing count to increase?

[**Play WordFrequency.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#WordFrequency)

<details>
<summary>Watch the repeating diagram</summary>

![java appears twice; python and sql appear once. LinkedHashMap keeps first-insertion order.](../../assets/diagrams/22-maps-example-2.svg)

java appears twice; python and sql appear once. LinkedHashMap keeps first-insertion order.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Read java at index 0. The key is absent, so old is zero.
2. Create the java mapping with count 1.
3. Read python at index 1; old defaults to zero.
4. Create python with count 1.
5. java appears again. Read the existing count of 1.
6. Update the existing java entry to 2; no new key is created.
7. Read sql, a new key; old is zero.
8. Create sql with count 1.
9. Iterate the first inserted key, java.
10. Next comes python.
11. Finally, print sql.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

Why can getOrDefault leave the map empty?

<details>
<summary>Check your reasoning</summary>

It only returns a value. Store the new count using put or use merge to combine the update.

</details>

### A common mistake

Map is not a List and has no positional get(index) operation unless its key type happens to be Integer. A missing key generally returns null; a null value may also be stored by some implementations, so containsKey can be important. Do not depend on HashMap order.

## Try it and check

Run the voting challenge with `A, B, A, B, C`. Both A and B should reach count 2. Write down whether your program returns all tied names or applies a rule such as alphabetical order. While processing the second A, show that `put` replaces the value for the existing key. Try a lookup for a name that never appears.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../21-queues-deques/README.md) · [All chapters](../../README.md) · [Next →](../23-iterate-and-sort/README.md)
