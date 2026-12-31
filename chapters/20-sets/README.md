# 20. Sets: uniqueness and ordering

[← Collections framework and Lists](../19-collections-lists/README.md) · [Course index](../../README.md) · [Queue, Deque and PriorityQueue →](../21-queues-deques/README.md)

## Let's understand it first

At a workshop, a student may submit the attendance form twice. We want to count each registration ID once. A Set is ideal when the requirement is uniqueness rather than storing duplicate entries.

<!-- course-visual:start -->
**Predict before watching.** Will registering the same ID twice increase the size?

<details>
<summary>Watch UniqueRegistration.java step by step</summary>

![S101 and S102 are accepted. Adding S101 again returns false; membership remains two unique IDs.](../../assets/diagrams/20-sets.svg)

S101 and S102 are accepted. Adding S101 again returns false; membership remains two unique IDs.

</details>

[Open the offline player file](../../docs/index.html#UniqueRegistration) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Set implementations

| Implementation | Main property |
| --- | --- |
| HashSet | Unique elements, no guaranteed iteration order |
| LinkedHashSet | Unique elements, preserves insertion order |
| TreeSet | Unique elements in sorted order |

add returns false if the set already contains an equivalent element. contains checks whether an element is present; remove removes an element. size counts unique elements.

Hash-based collections depend on equality and hashing. For custom objects, a correct equals and hashCode implementation is important. TreeSet uses its ordering to decide when elements compare as equal.

Use a Set instead of repeatedly searching a List for duplicate detection when uniqueness is your main goal.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: UniqueRegistration

**Source:** [UniqueRegistration.java](examples/UniqueRegistration.java)

#### UniqueRegistration.java

```java
import java.util.LinkedHashSet;
import java.util.Set;

public class UniqueRegistration {
    public static void main(String[] args) {
        Set<String> ids = new LinkedHashSet<>();
        System.out.println(ids.add("S101"));
        System.out.println(ids.add("S102"));
        System.out.println(ids.add("S101"));
        System.out.println(ids);
        System.out.println("Count: " + ids.size());
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/UniqueRegistration.java
java -cp out UniqueRegistration
```

**Output:**

```text
true
true
false
[S101, S102]
Count: 2
```

Adding S101 twice does not increase the size. LinkedHashSet preserves the order of the first insertion.

### Example 2: UniqueSortedMarks

**Source:** [UniqueSortedMarks.java](examples/UniqueSortedMarks.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Where do duplicate marks appear in the result?

<details>
<summary>Watch UniqueSortedMarks.java step by step</summary>

![HashSet stores only 80 and 60; TreeSet sorts the unique values and inserts 70 between them.](../../assets/diagrams/20-sets-example-2.svg)

HashSet stores only 80 and 60; TreeSet sorts the unique values and inserts 70 between them.

</details>

[Open the offline player file](../../docs/index.html#UniqueSortedMarks) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### UniqueSortedMarks.java

```java
import java.util.HashSet;
import java.util.TreeSet;
import java.util.Set;

public class UniqueSortedMarks {
    public static void main(String[] args) {
        Set<Integer> seen = new HashSet<>();
        seen.add(80);
        seen.add(60);
        seen.add(80);
        System.out.println(seen.contains(60));
        System.out.println(seen.size());
        Set<Integer> sorted = new TreeSet<>(seen);
        sorted.add(70);
        System.out.println(sorted);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/UniqueSortedMarks.java
java -cp out UniqueSortedMarks
```

**Output:**

```text
true
2
[60, 70, 80]
```

We do not depend on HashSet iteration order. TreeSet orders the unique numbers in natural ascending order.

## A common mistake

A HashSet does not promise insertion or sorted order. Choose LinkedHashSet or TreeSet when that requirement is important. A Set has no List-style get(index) method.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Which Set preserves insertion order?</summary>

LinkedHashSet.

</details>

<details>
<summary>Which Set sorts its elements?</summary>

TreeSet.

</details>

---

[← Collections framework and Lists](../19-collections-lists/README.md) · [Course index](../../README.md) · [Queue, Deque and PriorityQueue →](../21-queues-deques/README.md)
