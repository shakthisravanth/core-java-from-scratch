# 02. Variables, data types and user input

[← Previous](../01-first-java-program/README.md) · [All chapters](../../README.md) · [Next →](../03-operators-conversion/README.md)

**Your goal** — Choose a type for a value and validate keyboard input.

## The problem

When you order food online, the application remembers your name, quantity, price and whether payment is complete. Each value needs a place to live. In Java, that place has a name and a type.

### Variables are named places for values

A declaration tells Java the type and name of a variable; assignment gives it a value. Initialisation means giving a variable its first value. You can change the value later unless the variable is final.

| Type | Example | Use |
| --- | --- | --- |
| byte, short, int, long | 20, 5000, 900000L | Whole numbers of different ranges |
| float, double | 4.5f, 99.75 | Decimal numbers |
| char | 'A' | One UTF-16 code unit (often a single character) |
| boolean | true | Yes/no conditions |
| String | "Anu" | Text; a reference type, not a primitive |

Use int for ordinary whole numbers and double for basic decimal examples. Use long for larger integers. Real money applications need an exact representation such as integer minor units or BigDecimal, not arbitrary floating-point arithmetic.

### Reading input

Scanner reads data from System.in. nextInt reads a whole number; nextDouble reads a decimal number; nextLine reads a whole line. Java needs import java.util.Scanner before we use it. hasNextInt checks whether the next token can be read as an int without consuming it. If it cannot, display a clear message instead of calling nextInt.

A useful way to understand any program is Input → Processing → Output. Start with the first two questions: what values are coming in? What type should each value have?

---

## How does a typed value become a number?

A keyboard supplies characters. With input `3`, `hasNextInt()` checks whether the next token fits in an int. The token stays available until `nextInt()` consumes it. A second check asks whether the number makes sense for an order. Zero passes the first check and fails the second.

An `int` can hold 2,147,483,647 at most. A hundred million items at 25 each exceed that. Casting the first operand to `long` makes Java do the multiplication with a wider range. Assigning an already overflowing int product to a long would preserve the wrong answer.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/02-variables-types-input`, use the shorter commands under **Run it**.

### Example 1: StudentDetails

[StudentDetails.java](examples/StudentDetails.java)

```java
public class StudentDetails {
    public static void main(String[] args) {
        String name = "Anu";
        int age = 20;
        double percentage = 82.5;
        char grade = 'A';
        boolean enrolled = true;
        System.out.println(name);
        System.out.println(age);
        System.out.println(percentage);
        System.out.println(grade);
        System.out.println(enrolled);
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which variable holds a single character?

[**Play StudentDetails.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#StudentDetails)

<details>
<summary>Watch the repeating diagram</summary>

![Java assigns values to declared variables one at a time, then reads them to print.](../../assets/diagrams/02-variables-types-input.svg)

Java assigns values to declared variables one at a time, then reads them to print.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Assign "Anu" to name. Its declared type determines which values are allowed.
2. Assign 20 to age. Its declared type determines which values are allowed.
3. Assign 82.5 to percentage. Its declared type determines which values are allowed.
4. Assign 'A' to grade. Its declared type determines which values are allowed.
5. Assign true to enrolled. Its declared type determines which values are allowed.
6. Read the value of name and print it.
7. Read the value of age and print it.
8. Read the value of percentage and print it.
9. Read the value of grade and print it.
10. Read the value of enrolled and print it.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/StudentDetails.java
java -cp out StudentDetails
```

**Output:**

```text
Anu
20
82.5
A
true
```

Each variable has a type that matches its value. Try changing age to 21 and run again; the other values are unaffected.

### Example 2: OrderQuantity

[OrderQuantity.java](examples/OrderQuantity.java)

```java
import java.util.Scanner;

public class OrderQuantity {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter quantity: ");
        if (!sc.hasNextInt()) {
            System.out.println("Please enter a whole number.");
            sc.close();
            return;
        }
        int quantity = sc.nextInt();
        if (quantity <= 0) {
            System.out.println("Quantity must be positive.");
            sc.close();
            return;
        }
        int price = 25;
        long total = (long) quantity * price;
        System.out.println("Total: " + total);
        sc.close();
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** What happens if the customer enters zero?

[**Play OrderQuantity.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#OrderQuantity)

<details>
<summary>Watch the repeating diagram</summary>

![Illustrated input: 3. Scanner validates and reads it; quantity times price gives Total: 75.](../../assets/diagrams/02-variables-types-input-example-2.svg)

Illustrated input: 3. Scanner validates and reads it; quantity times price gives Total: 75.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The prompt appears and Scanner waits for the learner to type.
2. Input 3 is a whole number, so the error branch is skipped.
3. nextInt reads the token and stores 3 in quantity.
4. 3 is positive. Skip the rejection and continue with the order.
5. Store the fixed tea price, 25.
6. Use long arithmetic to multiply 3 by 25. Store 75 in total.
7. Print the total already stored in the variable.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/OrderQuantity.java
java -cp out OrderQuantity
```

**Input:**

```text
3
```

**Output:**

```text
Enter quantity: Total: 75
```

The prompt tells the customer what to enter. If the next input is not an int, the program displays Please enter a whole number and exits. Zero and negative quantities end the order. Casting quantity to long before multiplication gives enough room for every positive int multiplied by 25. Try 100000000 and expect 2500000000. For valid input, the program multiplies quantity by a fixed price and displays the bill. The output block shows program output only; in an interactive terminal, you will also see your typed input.

## Debug it

Read a number with `nextInt()` and a name with `nextLine()`. Why can the name be empty?

<details>
<summary>Check your reasoning</summary>

The line ending can remain after the number. If the name belongs on the following line, consume the remainder of the number line first.

</details>

### A common mistake

If you write int price = 99.5, Java rejects it because int cannot hold a fractional value. Also, a nextInt followed by nextLine may read the remaining empty line. Consume that remainder with an extra nextLine when mixing numeric and line input.

## Try it and check

Enter each value on a fresh run. Separate the prompt, the text you type, and the result. Compare the results with the sample trace, which records input `3`.

| Enter | Result after the prompt |
| --- | --- |
| `3` | `Total: 75` |
| `abc` | `Please enter a whole number.` |
| `0` | `Quantity must be positive.` |
| `100000000` | `Total: 2500000000` |

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Which type stores true or false?</summary>

boolean.

</details>

<details>
<summary>Is String a primitive?</summary>

No. It is a reference type.

</details>

---

[← Previous](../01-first-java-program/README.md) · [All chapters](../../README.md) · [Next →](../03-operators-conversion/README.md)
