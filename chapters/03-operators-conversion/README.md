# 03. Operators and type conversion

[← Previous](../02-variables-types-input/README.md) · [All chapters](../../README.md) · [Next →](../04-conditions/README.md)

**Your goal** — Evaluate an expression in order and predict its numeric type.

## The problem

Imagine a supermarket bill: calculate total cost, subtract a discount, check whether the customer qualifies for an offer, and split the bill. All four actions rely on operators.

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

## Why does the location of a cast matter?

Split 100 rupees between three people. Integer division gives each person 33, leaving 1. The identity `33 * 3 + 1 == 100` checks both operations. In `(double) (100 / 3)`, the parentheses force integer division first. The conversion produces 33.0. In `(double) 100 / 3`, a floating-point operand is present before division, so the result is approximately 33.333.

For a shopping bill, write intermediate values on paper. Multiplication forms the subtotal. Subtraction applies the discount. Only then can you compare the payable amount with a delivery threshold.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/03-operators-conversion`, use the shorter commands under **Run it**.

### Example 1: ShoppingBill

[ShoppingBill.java](examples/ShoppingBill.java)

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

<!-- course-visual:start -->
**Predict before watching.** Does the order qualify for free delivery?

[**Play ShoppingBill.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ShoppingBill)

<details>
<summary>Watch the repeating diagram</summary>

![Multiplication produces 360, subtraction gives 320, and the comparison 320 >= 300 is true.](../../assets/diagrams/03-operators-conversion.svg)

Multiplication produces 360, subtraction gives 320, and the comparison 320 >= 300 is true.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Multiply price and quantity first: 120 × 3 = 360.
2. Subtract the discount: 360 − 40 = 320.
3. 320 is at least 300, so the comparison is true.
4. Print the final bill amount.
5. Print the boolean delivery result.

</details>
<!-- course-visual:end -->

**Run it**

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

[SplitTheBill.java](examples/SplitTheBill.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Why do the two divisions give different answers?

[**Play SplitTheBill.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#SplitTheBill)

<details>
<summary>Watch the repeating diagram</summary>

![Integer division discards the fractional part; % gives the remainder; casting changes the arithmetic type.](../../assets/diagrams/03-operators-conversion-example-2.svg)

Integer division discards the fractional part; % gives the remainder; casting changes the arithmetic type.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. 100 ÷ 3 as int gives quotient 33; the fractional part is discarded.
2. 100 % 3 gives remainder 1.
3. Casting bill to double makes the division floating-point.
4. Casting 98.75 to int truncates the fractional part, producing 98.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

Why does `"Total " + 2 + 3` print Total 23?

<details>
<summary>Check your reasoning</summary>

The first addition builds text, so the next one appends text too. Use `"Total " + (2 + 3)` to add the numbers first.

</details>

### A common mistake

= stores a value; == compares values. Writing (double)(bill / people) converts an already truncated result. Cast an operand first: (double) bill / people.

## Try it and check

Predict the result of each expression before running `SplitTheBill`. Which result would change if you cast after dividing?

| Expression | Result | Reason |
| --- | --- | --- |
| `100 / 3` | `33` | Both operands are integers |
| `100 % 3` | `1` | Remainder after integer division |
| `(double) 100 / 3` | About `33.3333` | Cast happens before division |
| `(double) (100 / 3)` | `33.0` | The integer division already discarded the fraction |

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../02-variables-types-input/README.md) · [All chapters](../../README.md) · [Next →](../04-conditions/README.md)
