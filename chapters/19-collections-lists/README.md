# 19. Collections framework and Lists

[← Wrapper classes and generics](../18-wrappers-generics/README.md) · [Course index](../../README.md) · [Sets: uniqueness and ordering →](../20-sets/README.md)

## Let's understand it first

An attendance system does not know how many students will arrive today. If you used an array of size 20, the twenty-first student would be a problem. A collection can manage a changing group of values.

<!-- course-visual:start -->
**Predict before watching.** Which elements shift when an entry is inserted?

<details>
<summary>Watch AttendanceList.java step by step</summary>

![add(1, Priya) shifts Ravi and Meera; set replaces Anu; remove shifts Meera left. The final list is [Ananya, Priya, Meera].](../../assets/diagrams/19-collections-lists.svg)

add(1, Priya) shifts Ravi and Meera; set replaces Anu; remove shifts Meera left. The final list is [Ananya, Priya, Meera].

</details>

[Open the offline player file](../../docs/index.html#AttendanceList) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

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

A list declared List<String> gives a useful general interface while new ArrayList<>() selects the actual implementation.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: AttendanceList

**Source:** [AttendanceList.java](examples/AttendanceList.java)

#### AttendanceList.java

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

**Run from this chapter's folder:**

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

**Source:** [TravelRoute.java](examples/TravelRoute.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which stop remains after the route changes?

<details>
<summary>Watch TravelRoute.java step by step</summary>

![Home and College are linked first; inserting Bus stop reconnects the route between them. Traversal follows the new order.](../../assets/diagrams/19-collections-lists-example-2.svg)

Home and College are linked first; inserting Bus stop reconnects the route between them. Traversal follows the new order.

</details>

[Open the offline player file](../../docs/index.html#TravelRoute) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### TravelRoute.java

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

**Run from this chapter's folder:**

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

## A common mistake

List uses size(), not length. For List<Integer>, remove(2) means remove index 2, while remove(Integer.valueOf(2)) removes the value 2. Check that an index exists before accessing it.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Why prefer List<String> as the declared type?</summary>

It allows using the List contract with different implementations.

</details>

<details>
<summary>Can a List contain duplicates?</summary>

Yes.

</details>

---

[← Wrapper classes and generics](../18-wrappers-generics/README.md) · [Course index](../../README.md) · [Sets: uniqueness and ordering →](../20-sets/README.md)
