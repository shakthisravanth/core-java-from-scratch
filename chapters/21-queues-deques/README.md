# 21. Queue, Deque and PriorityQueue

[← Sets: uniqueness and ordering](../20-sets/README.md) · [Course index](../../README.md) · [Maps: key-value pairs and frequency →](../22-maps/README.md)

## Let's understand it first

At a railway ticket counter, the person who arrived first should normally be served first. In an undo operation, the most recent action should be undone first. These are two different requirements, and Java offers suitable collections for them.

<!-- course-visual:start -->
**Predict before watching.** Which ticket leaves first?

<details>
<summary>Watch TicketCounter.java step by step</summary>

![Anu arrives first and is served first. peek does not remove anything; after poll, Ravi becomes the next person.](../../assets/diagrams/21-queues-deques.svg)

Anu arrives first and is served first. peek does not remove anything; after poll, Ravi becomes the next person.

</details>

[Open the offline player file](../../docs/index.html#TicketCounter) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Queue: first in, first out

For a normal FIFO queue, items enter at the rear and leave at the front.

| Method | Behavior for a normal queue |
| --- | --- |
| offer(value) | Insert an item, returns success status |
| peek() | Read the head without removing, null if empty |
| poll() | Remove and return the head, null if empty |

add/remove/element are related operations but may throw when capacity or emptiness rules prevent the operation. For beginner programs, offer/poll/peek make empty handling simple.

### Deque: both ends

Deque (double-ended queue) can add and remove at both ends. Use ArrayDeque for a simple stack or FIFO queue. For stack behavior, push adds to the front and pop removes from the front (throws if empty); peek reads without removing.

### PriorityQueue: by priority, not arrival order

A PriorityQueue returns the least element according to its ordering by default. Repeated poll calls retrieve items in priority order. Do not assume printing or iterating a PriorityQueue displays sorted order. It can be customised with a Comparator.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: TicketCounter

**Source:** [TicketCounter.java](examples/TicketCounter.java)

#### TicketCounter.java

```java
import java.util.ArrayDeque;
import java.util.Queue;

public class TicketCounter {
    public static void main(String[] args) {
        Queue<String> waiting = new ArrayDeque<>();
        waiting.offer("Anu");
        waiting.offer("Ravi");
        waiting.offer("Meera");
        System.out.println("Next: " + waiting.peek());
        System.out.println("Served: " + waiting.poll());
        System.out.println("Next: " + waiting.peek());
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/TicketCounter.java
java -cp out TicketCounter
```

**Output:**

```text
Next: Anu
Served: Anu
Next: Ravi
```

offer adds at the back of this FIFO queue. peek checks the next person and poll serves/removes that person.

### Example 2: UndoAndPriority

**Source:** [UndoAndPriority.java](examples/UndoAndPriority.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which action is undone first?

<details>
<summary>Watch UndoAndPriority.java step by step</summary>

![Undo removes Type address, the last pushed action. PriorityQueue polls 1, 2, 3 regardless of insertion order.](../../assets/diagrams/21-queues-deques-example-2.svg)

Undo removes Type address, the last pushed action. PriorityQueue polls 1, 2, 3 regardless of insertion order.

</details>

[Open the offline player file](../../docs/index.html#UndoAndPriority) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### UndoAndPriority.java

```java
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.PriorityQueue;
import java.util.Queue;

public class UndoAndPriority {
    public static void main(String[] args) {
        Deque<String> actions = new ArrayDeque<>();
        actions.push("Type name");
        actions.push("Type address");
        System.out.println("Undo: " + actions.pop());
        Queue<Integer> priorities = new PriorityQueue<>();
        priorities.offer(3);
        priorities.offer(1);
        priorities.offer(2);
        while (!priorities.isEmpty()) {
            System.out.println(priorities.poll());
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/UndoAndPriority.java
java -cp out UndoAndPriority
```

**Output:**

```text
Undo: Type address
1
2
3
```

Stack behavior removes the latest action. The priority queue removes the least number first, regardless of the insertion order.

## A common mistake

poll on an empty queue returns null, whereas pop on an empty Deque throws. Check emptiness when necessary. ArrayDeque does not permit null elements.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>What does FIFO mean?</summary>

First in, first out.

</details>

<details>
<summary>What does peek do?</summary>

Reads the head without removing it.

</details>

---

[← Sets: uniqueness and ordering](../20-sets/README.md) · [Course index](../../README.md) · [Maps: key-value pairs and frequency →](../22-maps/README.md)
