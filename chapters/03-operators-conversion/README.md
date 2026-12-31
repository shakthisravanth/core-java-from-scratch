# 03. Operators and type conversion

[← Variables, data types and user input](../02-variables-types-input/README.md) · [Course index](../../README.md) · [Decision making: if, else and switch →](../04-conditions/README.md)

## Let's understand it first

Imagine a supermarket bill: calculate total cost, subtract a discount, check whether the customer qualifies for an offer, and split the bill. All four actions rely on operators.

<!-- course-visual:start -->
**Predict before watching.** Does the order qualify for free delivery?

<details>
<summary>Watch ShoppingBill.java step by step</summary>

![Multiplication produces 360, subtraction gives 320, and the comparison 320 >= 300 is true.](../../assets/diagrams/03-operators-conversion.svg)

Multiplication produces 360, subtraction gives 320, and the comparison 320 >= 300 is true.

</details>

[Open the offline player file](../../docs/index.html#ShoppingBill) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Arithmetic and comparisons

| Operator | Meaning | Sample |
| --- | --- | --- |
| + - * / % | Arithmetic | 17 % 5 is 2 |
| == != > < >= <= | Comparisons | 20 >= 18 is true |
| && \|\| ! | Logical AND, OR, NOT | age >= 18 && hasId |
| = += -= | Assignment and update | points += 10 |
| ++ -- | Increment and decrement | count++ |

Parentheses make your intention clear. Multiplication and division happen before addition and subtraction. Comparisons produce boolean values; logical operators combine them. && and || short-circuit, so their right-hand side is evaluated only when needed.

### Widening and narrowing

An int can be assigned to a double automatically. A double cannot be assigned to an int without an explicit cast; casting truncates the fractional part toward zero. A cast does not round.

Integer division drops the fractional part. If you need a decimal result, convert one operand before dividing.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: ShoppingBill

**Source:** [ShoppingBill.java](examples/ShoppingBill.java)

#### ShoppingBill.java

```java
public class ShoppingBill {
    public static void main(String[] args) {
        int price = 120;
        int quantity = 3;
        int discount = 40;
        int total = price * quantity - discount;
        boolean deliveryFree = total >= 300;
        System.out.println("Bill: " + total);
        System.out.println("Free delivery: " + deliveryFree);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/ShoppingBill.java
java -cp out ShoppingBill
```

**Output:**

```text
Bill: 320
Free delivery: true
```

Calculate the total first, then compare it with the delivery limit. The comparison result is a boolean, not another number.

### Example 2: SplitTheBill

**Source:** [SplitTheBill.java](examples/SplitTheBill.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Why do the two divisions give different answers?

<details>
<summary>Watch SplitTheBill.java step by step</summary>

![Integer division discards the fractional part; % gives the remainder; casting changes the arithmetic type.](../../assets/diagrams/03-operators-conversion-example-2.svg)

Integer division discards the fractional part; % gives the remainder; casting changes the arithmetic type.

</details>

[Open the offline player file](../../docs/index.html#SplitTheBill) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### SplitTheBill.java

```java
public class SplitTheBill {
    public static void main(String[] args) {
        int bill = 100;
        int people = 3;
        System.out.println(bill / people);
        System.out.println(bill % people);
        System.out.println((double) bill / people);
        double amount = 98.75;
        System.out.println((int) amount);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/SplitTheBill.java
java -cp out SplitTheBill
```

**Output:**

```text
33
1
33.333333333333336
98
```

100 divided by 3 gives quotient 33 and remainder 1. Casting bill before division makes it decimal division. The last line demonstrates truncation.

## A common mistake

= stores a value; == compares values. Writing (double)(bill / people) converts an already truncated result. Cast an operand first: (double) bill / people.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>What is 9 / 2 with int operands?</summary>

4.

</details>

<details>
<summary>What is 9 % 2?</summary>

1.

</details>

---

[← Variables, data types and user input](../02-variables-types-input/README.md) · [Course index](../../README.md) · [Decision making: if, else and switch →](../04-conditions/README.md)
