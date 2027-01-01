# 15. Exception handling

[← Previous](../14-packages-access/README.md) · [All chapters](../../README.md) · [Next →](../16-file-handling/README.md)

**Your goal** — Follow an exception from its origin to the matching handler.

## The problem

Imagine an ATM where someone enters text instead of an amount. The application should not simply disappear; it should handle the problem and respond appropriately. Exceptions describe exceptional conditions during program execution.

### Recover from a problem deliberately

A try block contains code that may fail. A matching catch handles a specific exception. A finally block normally runs as control leaves try/catch, whether an exception occurred or not. Use it for cleanup when appropriate; try-with-resources is often better for closeable resources.

Checked exceptions (for example IOException) must be caught or declared if they can escape a method. RuntimeException subclasses such as NumberFormatException and ArithmeticException are unchecked. Many unchecked exceptions signal incorrect input or programming errors.

throw actually raises an exception. throws in a method declaration describes exceptions that may propagate to the caller. Exception handling does not eliminate the need to validate input.

Catch the most specific exception you can handle. Do not catch and silently ignore every problem.

---

## Where does execution resume?

When integer division by zero throws ArithmeticException, the assignment cannot finish. Java skips the rest of that try block and searches for a matching catch. If the current method has no matching handler, the search continues in its caller. After a handled exception, execution ordinarily continues after the try, catch and finally structure.

Use throw to signal a particular failure, such as an invalid age. A throws clause declares potential exceptions to a caller. Catch specific exceptions where you can explain the problem or recover.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/15-exceptions`, use the shorter commands under **Run it**.

### Example 1: SafeDivision

[SafeDivision.java](examples/SafeDivision.java)

```java
public class SafeDivision {
    public static void main(String[] args) {
        int bill = 100;
        int people = 0;
        try {
            System.out.println(bill / people);
        } catch (ArithmeticException e) {
            System.out.println("People must be greater than zero.");
        } finally {
            System.out.println("Calculation finished.");
        }
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** What still runs after division fails?

[**Play SafeDivision.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#SafeDivision)

<details>
<summary>Watch the repeating diagram</summary>

![100 / 0 does not produce a result. The error is caught, and finally prints the cleanup message.](../../assets/diagrams/15-exceptions.svg)

100 / 0 does not produce a result. The error is caught, and finally prints the cleanup message.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The try block evaluates integer division with divisor zero.
2. ArithmeticException is thrown before println can produce a number.
3. Control transfers to the matching catch block.
4. The catch block explains the invalid divisor.
5. The finally block is executed after the handled exception.
6. finally prints the completion message.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/SafeDivision.java
java -cp out SafeDivision
```

**Output:**

```text
People must be greater than zero.
Calculation finished.
```

Integer division by zero raises ArithmeticException. Java skips the print operation, enters catch, and then executes finally. Always validate the divisor in real application logic.

### Example 2: AgeValidation

[AgeValidation.java](examples/AgeValidation.java)

```java
public class AgeValidation {
    static void register(int age) {
        if (age < 18) {
            throw new IllegalArgumentException("Minimum age is 18");
        }
        System.out.println("Registered");
    }
    public static void main(String[] args) {
        try {
            register(15);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        register(20);
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which call reaches the normal output?

[**Play AgeValidation.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AgeValidation)

<details>
<summary>Watch the repeating diagram</summary>

![register(15) throws IllegalArgumentException. main catches and prints the message; register(20) prints Registered.](../../assets/diagrams/15-exceptions-example-2.svg)

register(15) throws IllegalArgumentException. main catches and prints the message; register(20) prints Registered.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Pass 15 to the register method.
2. 15 < 18 is true; enter the invalid-age branch.
3. Throw the exception; the current register call ends before printing Registered.
4. main catches the exception and prints its message.
5. Pass valid age 20 into a new method call.
6. 20 < 18 is false; skip the throw statement.
7. The valid call reaches the print statement.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/AgeValidation.java
java -cp out AgeValidation
```

**Output:**

```text
Minimum age is 18
Registered
```

register rejects invalid age by throwing an exception. The caller decides how to handle that specific error. The valid call proceeds normally.

## Debug it

Why does a second input never get checked when the first input throws?

<details>
<summary>Check your reasoning</summary>

If both calls are inside the same try, the first failure skips the second call. Give each attempt its own handling boundary.

</details>

### A common mistake

Do not place catch (Exception e) before a catch for one of its subclasses: the latter becomes unreachable. finally is not an unconditional guarantee in unusual situations such as a JVM terminating abruptly.

## Try it and check

Run a successful division and then divide by zero. For each run, write down the last statement reached inside `try`, which handler runs, and whether the `finally` block and code after the block execute. The first failing operation jumps to the matching catch, skipping the rest of that `try` block.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Which keyword raises an exception?</summary>

throw.

</details>

<details>
<summary>Do unchecked exceptions have to be declared or caught by the compiler?</summary>

No.

</details>

---

[← Previous](../14-packages-access/README.md) · [All chapters](../../README.md) · [Next →](../16-file-handling/README.md)
