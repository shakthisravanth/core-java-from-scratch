# 02. Variables, data types and user input

[← Your first Java program](../01-first-java-program/README.md) · [Course index](../../README.md) · [Operators and type conversion →](../03-operators-conversion/README.md)

## Let's understand it first

When you order food online, the application remembers your name, quantity, price and whether payment is complete. Each value needs a place to live. In Java, that place has a name and a type.

<!-- course-visual:start -->
![Java assigns values to declared variables one at a time, then reads them to print.](../../assets/diagrams/02-variables-types-input.svg)

**Follow the execution:** Java assigns values to declared variables one at a time, then reads them to print.
<!-- course-visual:end -->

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

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: StudentDetails

**Source:** [StudentDetails.java](examples/StudentDetails.java)

#### StudentDetails.java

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

**Run from this chapter's folder:**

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

**Source:** [OrderQuantity.java](examples/OrderQuantity.java)

<!-- course-visual-example-2:start -->
![Illustrated input: 3. Scanner validates and reads it; quantity times price gives Total: 75.](../../assets/diagrams/02-variables-types-input-example-2.svg)

**Follow the execution:** Illustrated input: 3. Scanner validates and reads it; quantity times price gives Total: 75.
<!-- course-visual-example-2:end -->

#### OrderQuantity.java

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
        int price = 25;
        System.out.println("Total: " + (quantity * price));
        sc.close();
    }
}
```

**Run from this chapter's folder:**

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

The prompt tells the customer what to enter. If the next input is not an int, the program displays Please enter a whole number and exits. For valid input, the program multiplies quantity by a fixed price and displays the bill. The output block shows program output only; in an interactive terminal, you will also see your typed input.

## A common mistake

If you write int price = 99.5, Java rejects it because int cannot hold a fractional value. Also, a nextInt followed by nextLine may read the remaining empty line. Consume that remainder with an extra nextLine when mixing numeric and line input.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Your first Java program](../01-first-java-program/README.md) · [Course index](../../README.md) · [Operators and type conversion →](../03-operators-conversion/README.md)
