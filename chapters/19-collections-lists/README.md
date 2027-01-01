# 19. Collections framework and Lists

[← Previous](../18-wrappers-generics/README.md) · [All chapters](../../README.md) · [Next →](../20-sets/README.md)

**Your goal** — Choose a List operation and predict how positions change.

## The problem

An attendance system does not know how many students will arrive today. If you used an array of size 20, the twenty-first student would be a problem. A collection can manage a changing group of values.

### Understand the family first

The Java Collections Framework provides interfaces and implementations for managing groups of objects. A collection is not just one class.

| Need | Interface | Common implementation |
| --- | --- | --- |
| Keep ordered, indexed items; allow duplicates | List | ArrayList, LinkedList |
| Keep unique items | Set | HashSet, LinkedHashSet, TreeSet |
| Process pending items | Queue / Deque | ArrayDeque, PriorityQueue |
| Associate keys with values | Map | HashMap, LinkedHashMap, TreeMap |

Map belongs to the framework but is not a subtype of Collection. Collection is an interface; Collections is a utility class containing methods such as sort and reverse.

### Lists

A List preserves positional order, allows duplicate elements and supports indexed access. ArrayList uses a growable array; it is a sensible default for most ordinary lists. LinkedList is a doubly linked implementation and also implements Deque; indexed access may require traversal.

| Method | Meaning |
| --- | --- |
| add(value) | Append an element |
| add(index, value) | Insert at position |
| get(index) | Read at position |
| set(index, value) | Replace at position |
| remove(index) / remove(object) | Remove |
| size(), isEmpty() | Check size/status |
| contains(value) | Test membership |
| clear() | Remove all elements |

A list declared `List<String>` gives a useful general interface while new `ArrayList<>`() selects the actual implementation.

---

## What moves when a list grows?

Start with Anu, Ravi and Meera. Inserting Priya at position 1 keeps Anu at 0 and moves Ravi and Meera one place to the right. Replacing position 1 changes the value without changing the size. Removing that position closes the gap.

An ArrayList keeps references in an array. Access by index is direct, while an insertion near the front shifts many entries. A LinkedList locates a node by following links. Updating links is inexpensive once the node is known, but finding it by index can require many steps.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/19-collections-lists`, use the shorter commands under **Run it**.

### Example 1: AttendanceList

[AttendanceList.java](examples/AttendanceList.java)

```java
import java.util.ArrayList;
import java.util.List;

public class AttendanceList {
    public static void main(String[] args) {
        List<String> students = new ArrayList<>();
        students.add("Anu");
        students.add("Ravi");
        students.add("Meera");
        students.add(1, "Priya");
        students.set(0, "Ananya");
        students.remove("Ravi");
        System.out.println(students);
        System.out.println("First: " + students.get(0));
        System.out.println("Count: " + students.size());
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which elements shift when an entry is inserted?

[**Play AttendanceList.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AttendanceList)

<details>
<summary>Watch the repeating diagram</summary>

![add(1, Priya) shifts Ravi and Meera; set replaces Anu; remove shifts Meera left. The final list is [Ananya, Priya, Meera].](../../assets/diagrams/19-collections-lists.svg)

add(1, Priya) shifts Ravi and Meera; set replaces Anu; remove shifts Meera left. The final list is [Ananya, Priya, Meera].

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create an empty list; the shown slots are logical positions.
2. Append Anu at index 0.
3. Append Ravi at index 1.
4. Append Meera at index 2.
5. Insert Priya at index 1. Ravi and Meera shift right to make room.
6. Replace index 0; no elements shift and size stays 4.
7. Remove Ravi at index 2. Meera shifts left and size becomes 3.
8. Print the remaining list in its current order.
9. Read index 0; the value is Ananya.
10. size returns the number of elements, 3.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/AttendanceList.java
java -cp out AttendanceList
```

**Output:**

```text
[Ananya, Priya, Meera]
First: Ananya
Count: 3
```

Adding at index 1 shifts subsequent elements. set replaces an element. remove by value removes the first matching element.

### Example 2: TravelRoute

[TravelRoute.java](examples/TravelRoute.java)

```java
import java.util.LinkedList;
import java.util.List;

public class TravelRoute {
    public static void main(String[] args) {
        List<String> stops = new LinkedList<>();
        stops.add("Home");
        stops.add("College");
        stops.add(1, "Bus stop");
        for (String stop : stops) {
            System.out.println(stop);
        }
        System.out.println(stops.contains("College"));
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which stop remains after the route changes?

[**Play TravelRoute.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#TravelRoute)

<details>
<summary>Watch the repeating diagram</summary>

![Home and College are linked first; inserting Bus stop reconnects the route between them. Traversal follows the new order.](../../assets/diagrams/19-collections-lists-example-2.svg)

Home and College are linked first; inserting Bus stop reconnects the route between them. Traversal follows the new order.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create an empty LinkedList with no stop nodes.
2. Create the first node containing Home.
3. Append College and link Home to College.
4. Insert a node between Home and College; reconnect links in both directions.
5. The enhanced for loop visits Home first.
6. Follow the link to Bus stop.
7. Follow the next link to College.
8. contains finds College, so it returns true.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/TravelRoute.java
java -cp out TravelRoute
```

**Output:**

```text
Home
Bus stop
College
true
```

The list preserves route order. We can iterate using for-each without knowing whether the implementation is an ArrayList or LinkedList.

## Debug it

Why can remove(1) remove the wrong Integer from a list?

<details>
<summary>Check your reasoning</summary>

An int argument selects the index overload. Use remove(Integer.valueOf(1)) to remove the first occurrence of the value 1.

</details>

### A common mistake

List uses size(), not length. For `List<Integer>`, remove(2) means remove index 2, while remove(Integer.valueOf(2)) removes the value 2. Check that an index exists before accessing it.

## Try it and check

Start with `[60, 80, 90]`. With a list of integers, `remove(1)` removes the value at index 1, while `remove(Integer.valueOf(80))` removes the matching value wherever it is. Insert another item before the 80 and repeat both operations. Which one still removes 80?

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Why prefer List&lt;String&gt; as the declared type?</summary>

It allows using the List contract with different implementations.

</details>

<details>
<summary>Can a List contain duplicates?</summary>

Yes.

</details>

---

[← Previous](../18-wrappers-generics/README.md) · [All chapters](../../README.md) · [Next →](../20-sets/README.md)
