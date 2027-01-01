# 04. Decision making: if, else and switch

[← Previous](../03-operators-conversion/README.md) · [All chapters](../../README.md) · [Next →](../05-loops/README.md)

**Your goal** — Trace which branch runs and test its boundaries.

## The problem

A movie theatre checks your age before selling a ticket. A result application checks marks before displaying Pass or Fail. The application needs to choose one action based on a condition.

### Boolean decisions

An if block runs when its condition is true. An else block runs only if the if condition is false. When several ranges are involved, an if / else if / else chain checks from top to bottom and runs the first matching block.

For a fixed set of choices, such as a menu option, switch can be easier to read. A traditional switch uses case labels, break and default. break exits the switch; without it, execution may fall through.

Use braces even for one-line bodies while learning. It makes later edits safer.

Ask yourself: what is the exact decision? Where is the boundary? If 40 marks is the pass mark, 40 should pass.

---

## How does the order of tests change the answer?

For 72 marks, the test for at least 90 fails. The test for at least 60 succeeds, so the remaining tests are skipped. Reverse those two tests and a score of 95 would match the lower threshold first. In a descending grade scale, check the highest threshold first.

A boundary test uses values immediately around a change. Try 59, 60 and 61. Exactly 60 tells you whether the rule includes the threshold. A switch is useful when each choice is a specific value, such as a menu number.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/04-conditions`, use the shorter commands under **Run it**.

### Example 1: ExamResult

[ExamResult.java](examples/ExamResult.java)

```java
public class ExamResult {
    public static void main(String[] args) {
        int marks = 72;
        if (marks >= 90) {
            System.out.println("Excellent");
        } else if (marks >= 60) {
            System.out.println("Good");
        } else if (marks >= 40) {
            System.out.println("Pass");
        } else {
            System.out.println("Fail");
        }
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which test succeeds first?

[**Play ExamResult.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ExamResult)

<details>
<summary>Watch the repeating diagram</summary>

![72 fails the >= 90 condition, passes >= 60, and prints Good. Later branches are skipped.](../../assets/diagrams/04-conditions.svg)

72 fails the >= 90 condition, passes >= 60, and prints Good. Later branches are skipped.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Store 72, then start checking from the first condition.
2. 72 >= 90 is false; do not execute the Excellent branch.
3. Follow the false path to the next condition. 72 >= 60 is true.
4. Execute only this branch, then leave the entire if / else-if chain.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/ExamResult.java
java -cp out ExamResult
```

**Output:**

```text
Good
```

90 is checked first, then 60. Since 72 >= 60 is true, Java executes Good and skips the remaining branches.

### Example 2: CafeMenu

[CafeMenu.java](examples/CafeMenu.java)

```java
public class CafeMenu {
    public static void main(String[] args) {
        int choice = 2;
        switch (choice) {
            case 1:
                System.out.println("Tea");
                break;
            case 2:
                System.out.println("Coffee");
                break;
            case 3:
                System.out.println("Juice");
                break;
            default:
                System.out.println("Invalid choice");
        }
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which case runs, and where does it stop?

[**Play CafeMenu.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#CafeMenu)

<details>
<summary>Watch the repeating diagram</summary>

![Choice 2 matches case 2, prints Coffee, then break exits the switch.](../../assets/diagrams/04-conditions-example-2.svg)

Choice 2 matches case 2, prints Coffee, then break exits the switch.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Send the value 2 to switch for matching.
2. The selector matches case 2, so begin execution there.
3. Print Coffee; no Tea or Juice output is produced.
4. break exits the switch instead of falling through into case 3.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/CafeMenu.java
java -cp out CafeMenu
```

**Output:**

```text
Coffee
```

The switch matches case 2 and break exits the switch. Try a choice of 4 to see the default behavior.

## Debug it

Why might a single order print two menu items?

<details>
<summary>Check your reasoning</summary>

In a traditional colon-style switch, control can continue into the following case. End the selected case with break when each choice is independent.

</details>

### A common mistake

Do not use separate if blocks for mutually exclusive grade ranges unless that is intentional. Otherwise multiple messages can print. Put the stricter conditions first in an else-if chain.

## Try it and check

Test the values on either side of each grade threshold. For 90, stop tracing after the first match. When you try menu choice 4, predict which branch runs and whether any drink name is printed.

| Marks | Expected grade |
| --- | --- |
| 39 → 40 | Fail → Pass |
| 59 → 60 | Pass → Good |
| 89 → 90 | Good → Excellent |

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>If the first true branch runs, are later else-if branches checked?</summary>

No.

</details>

<details>
<summary>What is default used for?</summary>

A switch choice that matches no case.

</details>

---

[← Previous](../03-operators-conversion/README.md) · [All chapters](../../README.md) · [Next →](../05-loops/README.md)
