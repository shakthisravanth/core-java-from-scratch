# 05. Loops: repeating work without repeating code

[← Decision making: if, else and switch](../04-conditions/README.md) · [Course index](../../README.md) · [Methods: break a problem into smaller tasks →](../06-methods/README.md)

## Let's understand it first

Suppose you have to send a welcome message to five students. You could write the same print statement five times. But what if there are 6500 students? A loop lets one piece of code run repeatedly.

<!-- course-visual:start -->
**Predict before watching.** What is the last number printed, and which value fails the test?

<details>
<summary>Watch WelcomeMessages.java step by step</summary>

![i starts at 1, the body runs three times, and i = 4 ends the loop.](../../assets/diagrams/05-loops.svg)

i starts at 1, the body runs three times, and i = 4 ends the loop.

</details>

[Open the offline player file](../../docs/index.html#WelcomeMessages) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Choose the loop that matches the job

- Use for when the number of repetitions is known.
- Use while when repetition depends on a condition that may change.
- Use do-while when the body must run at least once, such as showing a menu before asking whether to continue.

A for loop has initialisation, condition and update. Think: start → check → execute → update → check again. The condition decides whether the body will run. A nested loop puts one loop inside another.

break stops the nearest loop; continue skips the rest of the current iteration. They are not interchangeable.

### Dry run: count from 1 to 3

| i | i <= 3 | Printed |
| --- | --- | --- |
| 1 | true | 1 |
| 2 | true | 2 |
| 3 | true | 3 |
| 4 | false | nothing |

A dry run simply means executing the program on paper. If you understand the loop on paper, writing it in Java becomes much easier.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: WelcomeMessages

**Source:** [WelcomeMessages.java](examples/WelcomeMessages.java)

#### WelcomeMessages.java

```java
public class WelcomeMessages {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            System.out.println("Welcome student " + i);
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/WelcomeMessages.java
java -cp out WelcomeMessages
```

**Output:**

```text
Welcome student 1
Welcome student 2
Welcome student 3
```

Initialise i once, check the condition before every iteration and increment after the body.

### Example 2: WalletAndMenu

**Source:** [WalletAndMenu.java](examples/WalletAndMenu.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which value does continue skip and which ends the loop?

<details>
<summary>Watch WalletAndMenu.java step by step</summary>

![while checks first; do-while shows the menu before checking choice; continue skips, and break exits.](../../assets/diagrams/05-loops-example-2.svg)

while checks first; do-while shows the menu before checking choice; continue skips, and break exits.

</details>

[Open the offline player file](../../docs/index.html#WalletAndMenu) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### WalletAndMenu.java

```java
import java.util.Scanner;

public class WalletAndMenu {
    public static void main(String[] args) {
        int balance = 30;
        while (balance >= 10) {
            balance -= 10;
            System.out.println("Remaining: " + balance);
        }
        Scanner sc = new Scanner(System.in);
        int choice;
        do {
            System.out.println("Menu shown");
            System.out.println("Enter choice (0 to exit):");
            if (!sc.hasNextInt()) {
                System.out.println("Please enter a whole number.");
                break;
            }
            choice = sc.nextInt();
        } while (choice != 0);
        sc.close();
        for (int n = 1; n <= 5; n++) {
            if (n == 2) continue;
            if (n == 4) break;
            System.out.println(n);
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/WalletAndMenu.java
java -cp out WalletAndMenu
```

**Input:**

```text
1
0
```

**Output:**

```text
Remaining: 20
Remaining: 10
Remaining: 0
Menu shown
Enter choice (0 to exit):
Menu shown
Enter choice (0 to exit):
1
3
```

The wallet loop stops when the balance is too small. The menu always runs at least once, reads a choice each time, and repeats while the choice is non-zero. Entering 0 exits the menu; an invalid number also stops it. Here, 1 shows the menu again and 0 exits. The last loop skips 2 and stops at 4.

## A common mistake

An infinite loop may happen if your condition never becomes false. Always identify what changes every iteration. Be careful with < versus <=: they differ at the boundary.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Which loop runs its body at least once?</summary>

do-while.

</details>

<details>
<summary>What does continue do?</summary>

Skips to the next iteration of the nearest loop.

</details>

---

[← Decision making: if, else and switch](../04-conditions/README.md) · [Course index](../../README.md) · [Methods: break a problem into smaller tasks →](../06-methods/README.md)
