# 07. Arrays: storing several values under one name

[← Methods: break a problem into smaller tasks](../06-methods/README.md) · [Course index](../../README.md) · [Strings and StringBuilder →](../08-strings/README.md)

## Let's understand it first

You have marks of 78, 90, 65 and 82 for four students. Four separate variables are possible, but finding the highest mark becomes unnecessarily difficult. An array allows you to keep related values together in fixed-size indexed storage.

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

<!-- course-visual:start -->
**Predict before watching.** What is in slots 0 through 3 after the third store?

<details>
<summary>Watch ClassMarks.java step by step</summary>

![The array stores 78, 90, 65 and 82 at indices 0–3. Traversal computes sum 315 and max 90.](../../assets/diagrams/07-arrays.svg)

The array stores 78, 90, 65 and 82 at indices 0–3. Traversal computes sum 315 and max 90.

</details>

[Open the offline player file](../../docs/index.html#ClassMarks) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Index, length and traversal

An array stores elements of one declared type. Its length is fixed after creation. Indexing starts at 0 and the last valid index is length - 1.

| Index | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| marks | 78 | 90 | 65 | 82 |

marks[1] is 90, not 78. marks.length is 4. The standard loop to visit every element uses i < marks.length.

Enhanced for works well when you need each value and don't need its index.

A two-dimensional Java array is an array of arrays. For a rectangular table, the first index selects the row, the second selects the column. Rows can also have different lengths. Use the selected row's length while traversing.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: ClassMarks

**Source:** [ClassMarks.java](examples/ClassMarks.java)

#### ClassMarks.java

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

**Run from this chapter's folder:**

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

**Source:** [ClassroomSeats.java](examples/ClassroomSeats.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** What happens to the column index after the first row?

<details>
<summary>Watch ClassroomSeats.java step by step</summary>

![The nested loops read each seat in row-major order, printing a newline after each row.](../../assets/diagrams/07-arrays-example-2.svg)

The nested loops read each seat in row-major order, printing a newline after each row.

</details>

[Open the offline player file](../../docs/index.html#ClassroomSeats) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### ClassroomSeats.java

```java
public class ClassroomSeats {
    public static void main(String[] args) {
        int[][] seats = {
            {1, 2, 3},
            {4, 5, 6}
        };
        for (int row = 0; row < seats.length; row++) {
            for (int col = 0; col < seats[row].length; col++) {
                System.out.print(seats[row][col] + " ");
            }
            System.out.println();
        }
    }
}
```

**Run from this chapter's folder:**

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

## A common mistake

i <= marks.length tries to access an invalid index. Use i < marks.length. If the array could be empty, check its length before accessing marks[0] or calculating an average.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Methods: break a problem into smaller tasks](../06-methods/README.md) · [Course index](../../README.md) · [Strings and StringBuilder →](../08-strings/README.md)
