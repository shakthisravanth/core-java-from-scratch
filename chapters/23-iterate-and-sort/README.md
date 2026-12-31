# 23. Iterators, sorting and choosing a collection

[← Maps: key-value pairs and frequency](../22-maps/README.md) · [Course index](../../README.md) · [Mini project: Student Registry →](../24-mini-project/README.md)

## Let's understand it first

A placement team needs to remove candidates who withdrew and sort the remaining candidates by marks. Collections become especially useful when you traverse or reorder them safely.

<!-- course-visual:start -->
**Predict before watching.** Which element does the iterator remove?

<details>
<summary>Watch RemoveWithdrawn.java step by step</summary>

![Ravi is safely removed through the iterator. The iterator visits Anu and Meera; sorting leaves [Anu, Meera].](../../assets/diagrams/23-iterate-and-sort.svg)

Ravi is safely removed through the iterator. The iterator visits Anu and Meera; sorting leaves [Anu, Meera].

</details>

[Open the offline player file](../../docs/index.html#RemoveWithdrawn) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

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

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: RemoveWithdrawn

**Source:** [RemoveWithdrawn.java](examples/RemoveWithdrawn.java)

#### RemoveWithdrawn.java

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

**Run from this chapter's folder:**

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

**Source:** [SortCandidates.java](examples/SortCandidates.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** What changes when you sort by marks?

<details>
<summary>Watch SortCandidates.java step by step</summary>

![Natural ordering places Anu before Ravi. A marks-descending comparator moves Ravi (90) before Anu (85).](../../assets/diagrams/23-iterate-and-sort-example-2.svg)

Natural ordering places Anu before Ravi. A marks-descending comparator moves Ravi (90) before Anu (85).

</details>

[Open the offline player file](../../docs/index.html#SortCandidates) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### SortCandidates.java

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

**Run from this chapter's folder:**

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

## A common mistake

Do not assume Collections.sort works on an unmodifiable list. A Comparator result of zero means the elements compare equally for that ordering, not necessarily that their objects are equal. Changing fields used in hashing or ordering while an object is in a set or map key can break lookups.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Maps: key-value pairs and frequency](../22-maps/README.md) · [Course index](../../README.md) · [Mini project: Student Registry →](../24-mini-project/README.md)
