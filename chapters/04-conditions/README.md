# 04. Decision making: if, else and switch

[← Operators and type conversion](../03-operators-conversion/README.md) · [Course index](../../README.md) · [Loops: repeating work without repeating code →](../05-loops/README.md)

## Let's understand it first

A movie theatre checks your age before selling a ticket. A result application checks marks before displaying Pass or Fail. The application needs to choose one action based on a condition.

<!-- course-visual:start -->
**Predict before watching.** Which test succeeds first?

<details>
<summary>Watch ExamResult.java step by step</summary>

![72 fails the >= 90 condition, passes >= 60, and prints Good. Later branches are skipped.](../../assets/diagrams/04-conditions.svg)

72 fails the >= 90 condition, passes >= 60, and prints Good. Later branches are skipped.

</details>

[Open the offline player file](../../docs/index.html#ExamResult) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Boolean decisions

An if block runs when its condition is true. An else block runs only if the if condition is false. When several ranges are involved, an if / else if / else chain checks from top to bottom and runs the first matching block.

For a fixed set of choices, such as a menu option, switch can be easier to read. A traditional switch uses case labels, break and default. break exits the switch; without it, execution may fall through.

Use braces even for one-line bodies while learning. It makes later edits safer.

Ask yourself: what is the exact decision? Where is the boundary? If 40 marks is the pass mark, 40 should pass.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: ExamResult

**Source:** [ExamResult.java](examples/ExamResult.java)

#### ExamResult.java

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

**Run from this chapter's folder:**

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

**Source:** [CafeMenu.java](examples/CafeMenu.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which case runs, and where does it stop?

<details>
<summary>Watch CafeMenu.java step by step</summary>

![Choice 2 matches case 2, prints Coffee, then break exits the switch.](../../assets/diagrams/04-conditions-example-2.svg)

Choice 2 matches case 2, prints Coffee, then break exits the switch.

</details>

[Open the offline player file](../../docs/index.html#CafeMenu) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### CafeMenu.java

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

**Run from this chapter's folder:**

```bash
javac -d out examples/CafeMenu.java
java -cp out CafeMenu
```

**Output:**

```text
Coffee
```

The switch matches case 2 and break exits the switch. Try a choice of 4 to see the default behavior.

## A common mistake

Do not use separate if blocks for mutually exclusive grade ranges unless that is intentional. Otherwise multiple messages can print. Put the stricter conditions first in an else-if chain.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Operators and type conversion](../03-operators-conversion/README.md) · [Course index](../../README.md) · [Loops: repeating work without repeating code →](../05-loops/README.md)
