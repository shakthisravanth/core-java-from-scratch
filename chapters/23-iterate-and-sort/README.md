# 23. Iterators, sorting and choosing a collection

[← Previous](../22-maps/README.md) · [All chapters](../../README.md) · [Next →](../24-mini-project/README.md)

**Your goal** — Remove entries safely and explain what a comparator returns.

## The problem

A placement team needs to remove candidates who withdrew and sort the remaining candidates by marks. Collections become especially useful when you traverse or reorder them safely.

### Different ways to traverse

- For-each is convenient for reading each element.
- A normal indexed loop works for List, especially when you need a position.
- Iterator offers hasNext() and next() and, when supported, remove() to remove the last returned element while iterating.

Do not structurally modify an ordinary ArrayList directly while traversing it with for-each. It may throw ConcurrentModificationException or behave unexpectedly. Use Iterator.remove, removeIf or a suitable separate result list.

### Sorting

Collections.sort(list) sorts a mutable list using natural order. Comparable describes a class's natural order with compareTo. Comparator specifies an alternative order and is particularly useful when sorting by a particular field.

A lambda is a concise way to implement a functional interface (an interface with one abstract method). A Comparator has a single abstract compare operation; lambdas let us express how two items should be ordered. Prefer Integer.compare(a, b) over subtracting values, which could overflow.

| Requirement | First choice to consider |
| --- | --- |
| Growable ordered data | ArrayList |
| Unique items with no order requirement | HashSet |
| Unique items in insertion order | LinkedHashSet |
| Unique sorted items | TreeSet |
| FIFO tasks or stack behavior | ArrayDeque |
| Priority-based retrieval | PriorityQueue |
| Key → value lookup | HashMap |
| Keys in insertion/sorted order | LinkedHashMap / TreeMap |

---

## Which candidate comes first?

An iterator remembers its current position. Calling next returns the next item and establishes which item remove can delete. Removing through that iterator lets it adjust its own position. Avoid another remove until next succeeds again.

For comparison, a negative result puts the first argument earlier, zero means a tie and a positive result puts it later. Comparing b’s marks with a’s reverses the normal order. Use thenComparing to decide how a tie should be broken. A stable list sort preserves input order when the comparison returns zero.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/23-iterate-and-sort`, use the shorter commands under **Run it**.

### Example 1: RemoveWithdrawn

[RemoveWithdrawn.java](examples/RemoveWithdrawn.java)

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Iterator;
import java.util.List;

public class RemoveWithdrawn {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(Arrays.asList("Ravi", "Anu", "Meera"));
        Iterator<String> it = names.iterator();
        while (it.hasNext()) {
            if (it.next().equals("Ravi")) {
                it.remove();
            }
        }
        Collections.sort(names);
        System.out.println(names);
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which element does the iterator remove?

[**Play RemoveWithdrawn.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#RemoveWithdrawn)

<details>
<summary>Watch the repeating diagram</summary>

![Ravi is safely removed through the iterator. The iterator visits Anu and Meera; sorting leaves [Anu, Meera].](../../assets/diagrams/23-iterate-and-sort.svg)

Ravi is safely removed through the iterator. The iterator visits Anu and Meera; sorting leaves [Anu, Meera].

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create an iterator positioned before the first element.
2. next returns Ravi and equals matches the withdrawn name.
3. Remove the last returned element through the iterator; Anu and Meera shift left.
4. Continue iteration: Anu is not Ravi, so keep it.
5. Next is Meera; no removal is needed. Iteration ends afterward.
6. Sort the remaining names in natural order; they are already ordered.
7. Print the final list.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/RemoveWithdrawn.java
java -cp out RemoveWithdrawn
```

**Output:**

```text
[Anu, Meera]
```

The iterator removes the item it just returned. Collections.sort then sorts the remaining names alphabetically.

### Example 2: SortCandidates

[SortCandidates.java](examples/SortCandidates.java)

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

class Candidate implements Comparable<Candidate> {
    String name;
    int marks;
    Candidate(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }
    @Override
    public int compareTo(Candidate other) {
        return name.compareTo(other.name);
    }
    @Override
    public String toString() {
        return name + ": " + marks;
    }
}

public class SortCandidates {
    public static void main(String[] args) {
        List<Candidate> candidates = new ArrayList<>();
        candidates.add(new Candidate("Ravi", 90));
        candidates.add(new Candidate("Anu", 85));
        Collections.sort(candidates);
        System.out.println(candidates);
        Comparator<Candidate> byMarks = (a, b) -> Integer.compare(b.marks, a.marks);
        candidates.sort(byMarks);
        System.out.println(candidates);
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** What changes when you sort by marks?

[**Play SortCandidates.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#SortCandidates)

<details>
<summary>Watch the repeating diagram</summary>

![Natural ordering places Anu before Ravi. A marks-descending comparator moves Ravi (90) before Anu (85).](../../assets/diagrams/23-iterate-and-sort-example-2.svg)

Natural ordering places Anu before Ravi. A marks-descending comparator moves Ravi (90) before Anu (85).

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Add a reference to Ravi's Candidate object at index 0.
2. Append a reference to Anu's Candidate object at index 1.
3. compareTo orders by name: Anu comes before Ravi.
4. Print the name-ordered list.
5. Create a separate comparator for higher marks first.
6. 90 is greater than 85, so Ravi moves ahead of Anu.
7. Print the descending-marks order.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/SortCandidates.java
java -cp out SortCandidates
```

**Output:**

```text
[Anu: 85, Ravi: 90]
[Ravi: 90, Anu: 85]
```

Comparable defines the natural order by name. The Comparator defines a separate descending-marks order. The lambda receives two candidates and returns their comparison result.

## Debug it

Why can subtracting two scores produce the wrong order for very large signed values?

<details>
<summary>Check your reasoning</summary>

The subtraction can overflow. Integer.compare expresses the ordering directly and handles both extremes.

</details>

### A common mistake

Do not assume Collections.sort works on an unmodifiable list. A Comparator result of zero means the elements compare equally for that ordering, not necessarily that their objects are equal. Changing fields used in hashing or ordering while an object is in a set or map key can break lookups.

## Try it and check

Give two candidates the same marks. Sort by marks alone, then use `thenComparing` to sort equal marks by name. Predict the order before each run. Natural order comes from `Comparable`; the marks and name rules come from the `Comparator` passed to this sort.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>When is an Iterator particularly useful?</summary>

When traversing a collection and safely removing elements through its supported removal operation.

</details>

<details>
<summary>What is the difference between Comparable and Comparator?</summary>

Comparable defines natural order on a class; Comparator defines an alternative comparison.

</details>

---

[← Previous](../22-maps/README.md) · [All chapters](../../README.md) · [Next →](../24-mini-project/README.md)
