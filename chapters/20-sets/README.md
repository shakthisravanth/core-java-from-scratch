# 20. Sets: uniqueness and ordering

[← Previous](../19-collections-lists/README.md) · [All chapters](../../README.md) · [Next →](../21-queues-deques/README.md)

**Your goal** — Explain how a set decides whether to accept a value.

## The problem

At a workshop, a student may submit the attendance form twice. We want to count each registration ID once. A Set is ideal when the requirement is uniqueness rather than storing duplicate entries.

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

## What makes two entries duplicates?

A HashSet first uses a hash code to narrow the search, then checks equality among candidates. Equal objects must have the same hash code. Different objects can share a hash code. For a student identified by roll number, define equals and hashCode consistently from that stable identifier.

LinkedHashSet keeps insertion order. TreeSet uses its ordering comparison to decide whether an entry is already present. If a comparison uses marks alone, two students with equal marks could collapse into a single entry. Add a roll number tie-breaker when both students must remain.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/20-sets`, use the shorter commands under **Run it**.

### Example 1: UniqueRegistration

[UniqueRegistration.java](examples/UniqueRegistration.java)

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

<!-- course-visual:start -->
**Predict before watching.** Will registering the same ID twice increase the size?

[**Play UniqueRegistration.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#UniqueRegistration)

<details>
<summary>Watch the repeating diagram</summary>

![S101 and S102 are accepted. Adding S101 again returns false; membership remains two unique IDs.](../../assets/diagrams/20-sets.svg)

S101 and S102 are accepted. Adding S101 again returns false; membership remains two unique IDs.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The set begins empty.
2. S101 is not present: insert it and return true.
3. S102 is new, so insert it after S101.
4. S101 reaches the membership check. It is already present.
5. Reject the duplicate; add returns false and size stays 2.
6. LinkedHashSet displays unique IDs in insertion order.
7. The duplicate never increased the count.

</details>
<!-- course-visual:end -->

**Run it**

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

[UniqueSortedMarks.java](examples/UniqueSortedMarks.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Where do duplicate marks appear in the result?

[**Play UniqueSortedMarks.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#UniqueSortedMarks)

<details>
<summary>Watch the repeating diagram</summary>

![HashSet stores only 80 and 60; TreeSet sorts the unique values and inserts 70 between them.](../../assets/diagrams/20-sets-example-2.svg)

HashSet stores only 80 and 60; TreeSet sorts the unique values and inserts 70 between them.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Add 80 to the HashSet.
2. Add 60 as a separate unique member.
3. The second 80 is rejected; there are still only two members.
4. 60 is a member, so contains returns true.
5. Two unique values remain.
6. Construct a TreeSet whose iteration order is 60, then 80.
7. Insert the new value into its sorted position between 60 and 80.
8. TreeSet's iteration order produces the ascending values.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

Why does the first printed value change after switching set implementations?

<details>
<summary>Check your reasoning</summary>

A HashSet makes no iteration-order promise. Choose LinkedHashSet for arrival order or TreeSet for sorted order.

</details>

### A common mistake

A HashSet does not promise insertion or sorted order. Choose LinkedHashSet or TreeSet when that requirement is important. A Set has no List-style get(index) method.

## Try it and check

Try inserting `banana`, `apple`, `banana`, and `mango` into three sets. Predict size 3 in each case. A `LinkedHashSet` remembers insertion order, a `TreeSet` sorts the values, and a `HashSet` provides no iteration order guarantee. Check order only for the two implementations that promise one.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../19-collections-lists/README.md) · [All chapters](../../README.md) · [Next →](../21-queues-deques/README.md)
