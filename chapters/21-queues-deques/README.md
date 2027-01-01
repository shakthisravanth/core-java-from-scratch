# 21. Queue, Deque and PriorityQueue

[← Previous](../20-sets/README.md) · [All chapters](../../README.md) · [Next →](../22-maps/README.md)

**Your goal** — Choose which end of a queue should receive and release items.

## The problem

At a railway ticket counter, the person who arrived first should normally be served first. In an undo operation, the most recent action should be undone first. These are two different requirements, and Java offers suitable collections for them.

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

## Who leaves first?

Offer A, B and C to a FIFO queue. Poll returns A and peek then shows B without removing it. For an undo stack, push the same three actions onto a deque. Pop removes C because it is the most recent action.

PriorityQueue chooses the next item by its ordering rule. With natural integer order, inserting 3, 1 and 2 makes 1 the head. Repeated poll calls reveal priority order. A loop over the underlying queue can show a different sequence.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/21-queues-deques`, use the shorter commands under **Run it**.

### Example 1: TicketCounter

[TicketCounter.java](examples/TicketCounter.java)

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

<!-- course-visual:start -->
**Predict before watching.** Which ticket leaves first?

[**Play TicketCounter.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#TicketCounter)

<details>
<summary>Watch the repeating diagram</summary>

![Anu arrives first and is served first. peek does not remove anything; after poll, Ravi becomes the next person.](../../assets/diagrams/21-queues-deques.svg)

Anu arrives first and is served first. peek does not remove anything; after poll, Ravi becomes the next person.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Begin with an empty queue.
2. Anu joins the empty queue at its front.
3. Ravi joins behind Anu at the rear.
4. Meera joins behind Ravi.
5. peek reads Anu without removing the front element.
6. poll removes Anu. Ravi and Meera advance in the logical queue.
7. Ravi is now the front. peek leaves Ravi in the queue.

</details>
<!-- course-visual:end -->

**Run it**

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

[UndoAndPriority.java](examples/UndoAndPriority.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Which action is undone first?

[**Play UndoAndPriority.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#UndoAndPriority)

<details>
<summary>Watch the repeating diagram</summary>

![Undo removes Type address, the last pushed action. PriorityQueue polls 1, 2, 3 regardless of insertion order.](../../assets/diagrams/21-queues-deques-example-2.svg)

Undo removes Type address, the last pushed action. PriorityQueue polls 1, 2, 3 regardless of insertion order.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Push the first action to the top.
2. Push Type address on top; Type name is below it.
3. Pop the top action, Type address. Type name becomes the top.
4. Insert 3 as the only priority element.
5. Insert 1; restore min-heap order so the smallest value is at the root.
6. Insert 2 as another child. The minimum remains 1.
7. poll returns 1. Move 2 into the root to restore heap order.
8. poll returns 2; 3 is now the only remaining element.
9. poll returns 3. The priority queue is empty.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

What happens when a queue is empty and you call remove()?

<details>
<summary>Check your reasoning</summary>

It throws NoSuchElementException. For an ArrayDeque, poll returns null and lets the caller handle an empty queue explicitly.

</details>

### A common mistake

poll on an empty queue returns null, whereas pop on an empty Deque throws. Check emptiness when necessary. ArrayDeque does not permit null elements.

## Try it and check

Mark the front and back after each queue operation. Compare `peek()` with `poll()` when the queue has an item and when it is empty. In the priority exercise, insert two items with equal priority. If their order matters, define a secondary comparison or an explicit arrival field.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../20-sets/README.md) · [All chapters](../../README.md) · [Next →](../22-maps/README.md)
