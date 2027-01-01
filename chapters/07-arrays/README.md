# 07. Arrays: storing several values under one name

[← Previous](../06-methods/README.md) · [All chapters](../../README.md) · [Next →](../08-strings/README.md)

**Your goal** — Create indexed storage and traverse it without reading past the end.

## The problem

You have marks of 78, 90, 65 and 82 for four students. Four separate variables are possible, but finding the highest mark becomes unnecessarily difficult. An array allows you to keep related values together in fixed-size indexed storage.

### Index, length and traversal

An array stores elements of one declared type. Its length is fixed after creation. Indexing starts at 0 and the last valid index is length - 1.

| Index | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| marks | 78 | 90 | 65 | 82 |

marks[1] is 90, not 78. marks.length is 4. The standard loop to visit every element uses i < marks.length.

Enhanced for works well when you need each value and don't need its index.

A two-dimensional Java array is an array of arrays. For a rectangular table, the first index selects the row, the second selects the column. Rows can also have different lengths. Use the selected row's length while traversing.

---

## What does an index measure?

An index counts the positions from the start. The first value is zero positions away, so four slots have indices 0, 1, 2 and 3. The length is 4. Reading index 4 would ask for a fifth slot.

With `int[] marks = new int[4];` every slot starts at zero. The assignment `marks[1] = 90;` replaces one slot and leaves the length at four. Reading `int copy = marks[1];` gives copy its own number. Changing copy later leaves the slot alone. An enhanced for loop is convenient for reading. Use an index when you need to replace a value.

A two-dimensional Java array holds references to rows. Each row has its own length, so an inner loop should use `seats[row].length`.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/07-arrays`, use the shorter commands under **Run it**.

### Example 1: ClassMarks

[ClassMarks.java](examples/ClassMarks.java)

```java
public class ClassMarks {
    public static void main(String[] args) {
        int[] marks = {78, 90, 65, 82};
        int max = marks[0];
        int sum = 0;
        for (int mark : marks) {
            sum += mark;
            if (mark > max) {
                max = mark;
            }
        }
        System.out.println("Highest: " + max);
        System.out.println("Average: " + (double) sum / marks.length);
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** What is in slots 0 through 3 after the third store?

[**Play ClassMarks.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ClassMarks)

<details>
<summary>Watch the repeating diagram</summary>

![The array stores 78, 90, 65 and 82 at indices 0–3. Traversal computes sum 315 and max 90.](../../assets/diagrams/07-arrays.svg)

The array stores 78, 90, 65 and 82 at indices 0–3. Traversal computes sum 315 and max 90.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Allocate four int slots. Each starts at 0 before the initializer stores its values.
2. Copy 78 into marks[0]. The other slots keep their values.
3. Copy 90 into marks[1]. The other slots keep their values.
4. Copy 65 into marks[2]. The other slots keep their values.
5. Copy 82 into marks[3]. The other slots keep their values.
6. Read index 0 and initialise max to 78.
7. Start the running sum at zero.
8. Visit the next element (78); mark receives its value.
9. Add 78 to the running total: sum becomes 78.
10. 78 is not larger than 78; keep max unchanged.
11. Visit the next element (90); mark receives its value.
12. Add 90 to the running total: sum becomes 168.
13. 90 is larger than the previous max, so replace max with 90.
14. Visit the next element (65); mark receives its value.
15. Add 65 to the running total: sum becomes 233.
16. 65 is not larger than 90; keep max unchanged.
17. Visit the next element (82); mark receives its value.
18. Add 82 to the running total: sum becomes 315.
19. 82 is not larger than 90; keep max unchanged.
20. Traversal finished. Print the highest mark, 90.
21. Divide sum 315 by length 4, giving 78.75.

</details>
<!-- course-visual:end -->

<details>
<summary>Reveal each array state</summary>

| Event | Index 0 | Index 1 | Index 2 | Index 3 |
|---|---:|---:|---:|---:|
| Allocate the array | 0 | 0 | 0 | 0 |
| Store 78 | 78 | 0 | 0 | 0 |
| Store 90 | 78 | 90 | 0 | 0 |
| Store 65 | 78 | 90 | 65 | 0 |
| Store 82 | 78 | 90 | 65 | 82 |

The zeros show the default values during initialization. The next Java statement sees the fully initialized array.

</details>

**Run it**

```bash
javac -d out examples/ClassMarks.java
java -cp out ClassMarks
```

**Output:**

```text
Highest: 90
Average: 78.75
```

Start max with a real array element, not an assumed value like 0. The loop visits each mark, updates the total, and updates max only when necessary. This example assumes a non-empty array.

### Example 2: ClassroomSeats

[ClassroomSeats.java](examples/ClassroomSeats.java)

```java
public class ClassroomSeats {
    public static void main(String[] args) {
        int[][] seats = {
            {1, 2, 3},
            {4, 5, 6}
        };
        for (int row = 0; row < seats.length; row++) {
            for (int col = 0; col < seats[row].length; col++) {
                if (col > 0) System.out.print(" ");
                System.out.print(seats[row][col]);
            }
            System.out.println();
        }
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** What happens to the column index after the first row?

[**Play ClassroomSeats.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ClassroomSeats)

<details>
<summary>Watch the repeating diagram</summary>

![The nested loops read each seat in row-major order, printing a newline after each row.](../../assets/diagrams/07-arrays-example-2.svg)

The nested loops read each seat in row-major order, printing a newline after each row.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Initialise row 0, column 0 with 1.
2. Initialise row 0, column 1 with 2.
3. Initialise row 0, column 2 with 3.
4. Initialise row 1, column 0 with 4.
5. Initialise row 1, column 1 with 5.
6. Initialise row 1, column 2 with 6.
7. Start at the first row. The inner loop visits its columns.
8. Initialise the inner loop at column 0 for row 0.
9. Read seats[0][0] = 1 and print it.
10. Read seats[0][1] = 2 and print it.
11. Read seats[0][2] = 3 and print it.
12. The first row is complete. println moves the console to the next line.
13. Advance to row 1, then initialise its inner loop.
14. The inner loop starts again at column 0.
15. Read seats[1][0] = 4 and print it.
16. Read seats[1][1] = 5 and print it.
17. Read seats[1][2] = 6 and print it.
18. After the last column of each row, println ends that row.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/ClassroomSeats.java
java -cp out ClassroomSeats
```

**Output:**

```text
1 2 3
4 5 6
```

The outer loop selects a row and the inner loop visits the seats in that row. A newline separates the rows.

## Debug it

A maximum calculation returns zero for [-8, -3]. What happened?

<details>
<summary>Check your reasoning</summary>

Initialising max to zero assumes a nonnegative result. Check that the array is nonempty, then initialise max from its first value.

</details>

### A common mistake

i <= marks.length tries to access an invalid index. Use i < marks.length. If the array could be empty, check its length before accessing marks[0] or calculating an average.

## Try it and check

For a four-element array, read `marks[0]` and `marks[marks.length - 1]`, then predict what happens at `marks[marks.length]`. The first two reads work. The third throws `ArrayIndexOutOfBoundsException`. In the two-dimensional exercise, test rows of different lengths and ask why the inner loop must use `seats[row].length` rather than the first row’s length.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>What is the first array index?</summary>

0.

</details>

<details>
<summary>Can an array's length change?</summary>

No. Create another array or use an appropriate collection.

</details>

---

[← Previous](../06-methods/README.md) · [All chapters](../../README.md) · [Next →](../08-strings/README.md)
