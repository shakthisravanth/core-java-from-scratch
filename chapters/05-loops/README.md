# 05. Loops: repeating work without repeating code

[← Previous](../04-conditions/README.md) · [All chapters](../../README.md) · [Next →](../06-methods/README.md)

**Your goal** — Trace the condition, body and update separately.

## The problem

Suppose you have to send a welcome message to five students. You could write the same print statement five times. But what if there are 6500 students? A loop lets one piece of code run repeatedly.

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

## When does the next iteration begin?

Think of the condition as a question Java asks before every visit to a for-loop body. Initialisation happens once. After the body finishes, Java applies the update and asks again. The last test matters even when it prints nothing.

For a wallet with 30 and a cost of 10, the successive balances after purchase are 20, 10 and 0. A condition of `balance >= cost` permits the last purchase. A strict greater-than comparison leaves 10 unused. A menu that must appear before the user can choose belongs in a do-while loop.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/05-loops`, use the shorter commands under **Run it**.

### Example 1: WelcomeMessages

[WelcomeMessages.java](examples/WelcomeMessages.java)

```java
public class WelcomeMessages {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            System.out.println("Welcome student " + i);
        }
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** What is the last number printed, and which value fails the test?

[**Play WelcomeMessages.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#WelcomeMessages)

<details>
<summary>Watch the repeating diagram</summary>

![i starts at 1, the body runs three times, and i = 4 ends the loop.](../../assets/diagrams/05-loops.svg)

i starts at 1, the body runs three times, and i = 4 ends the loop.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Initialise i to 1 before the first condition check.
2. Check 1 <= 3: true, so enter the body.
3. Execute the body for i = 1.
4. i++ changes 1 to 2; return to the check.
5. Check 2 <= 3: true, so enter the body.
6. Execute the body for i = 2.
7. i++ changes 2 to 3; return to the check.
8. Check 3 <= 3: true, so enter the body.
9. Execute the body for i = 3.
10. i++ changes 3 to 4; return to the check.
11. 4 <= 3 is false. Exit the loop without executing the body.

</details>
<!-- course-visual:end -->

**Run it**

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

[WalletAndMenu.java](examples/WalletAndMenu.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Which value does continue skip and which ends the loop?

[**Play WalletAndMenu.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#WalletAndMenu)

<details>
<summary>Watch the repeating diagram</summary>

![while checks first; do-while shows the menu before checking choice; continue skips, and break exits.](../../assets/diagrams/05-loops-example-2.svg)

while checks first; do-while shows the menu before checking choice; continue skips, and break exits.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. 30 >= 10 is true. Enter the while body.
2. Subtract 10 from balance, changing it from 30 to 20.
3. Print the remaining balance, 20.
4. 20 >= 10 is true. Enter the while body.
5. Subtract 10 from balance, changing it from 20 to 10.
6. Print the remaining balance, 10.
7. 10 >= 10 is true. Enter the while body.
8. Subtract 10 from balance, changing it from 10 to 0.
9. Print the remaining balance, 0.
10. 0 >= 10 is false; leave the while loop.
11. do-while executes the body at least once, before checking choice.
12. Display the prompt and wait for the next numeric choice.
13. Assume the learner enters 1; Scanner stores it in choice.
14. 1 != 0 is true, so return to the menu body.
15. The menu is printed again.
16. Display the prompt and wait for the next numeric choice.
17. Assume the next input is 0.
18. 0 != 0 is false. The menu loop ends.
19. Begin the final for loop with n = 1.
20. n = 1 is printed.
21. At n = 2, continue skips the print and moves to the update.
22. n = 3 does not match either condition, so print it.
23. At n = 4, break exits the for loop; 5 is never reached.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

What goes wrong if a while loop reaches continue before incrementing its counter?

<details>
<summary>Check your reasoning</summary>

The same value can trigger continue forever. Move the update before that path or put it in a for-loop update clause.

</details>

### A common mistake

An infinite loop may happen if your condition never becomes false. Always identify what changes every iteration. Be careful with < versus <=: they differ at the boundary.

## Try it and check

Pause the `WalletAndMenu` trace at each transition. The wallet loop checks its balance, then subtracts 10. The menu loop shows a prompt before its test and reads the recorded inputs `1` and `0` on separate turns. The final loop uses `continue` to skip printing 2 and `break` to stop before printing 4. Predict what prints if the final loop removes only the `continue` line.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../04-conditions/README.md) · [All chapters](../../README.md) · [Next →](../06-methods/README.md)
