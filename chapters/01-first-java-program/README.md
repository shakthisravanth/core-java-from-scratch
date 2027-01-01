# 01. Your first Java program

[← Previous](../../START_HERE.md) · [All chapters](../../README.md) · [Next →](../02-variables-types-input/README.md)

**Your goal** — Compile a source file and explain where execution starts.

## The problem

Imagine giving instructions to a friend: open the shop, greet the customer, and display the price. A program is a set of instructions for a computer. We are going to start by asking Java to display one message. Nothing more.

### From an instruction to a running program

- **JDK (Java Development Kit):** tools for writing, compiling and running Java. Install a JDK, not only a runtime.
- **JRE (Java Runtime Environment):** the JVM and supporting libraries needed to run Java programs. In modern JDK distributions the runtime components are included in the JDK; a separate JRE installation is not required for this course.
- **Source code:** what you write in a file ending in .java.
- **Compiler:** checks the source and creates bytecode in a .class file.
- **JVM (Java Virtual Machine):** runs the compiled bytecode on your machine.

The basic journey is: Write .java → compile → run bytecode.

### Read the first program slowly

Java needs a class to contain the program. For now, think of the class as a named container. The main method is where execution begins. System.out.println displays a message on a new line.

Do not worry about memorising every word in the main declaration today. You will understand public, static, void and String later.

A Java statement usually ends with a semicolon. Java is case-sensitive: Hello and hello are different names. A public class and its file must have the same name.

---

## What happens after you save?

Saving writes text to `HelloJava.java`. Running `javac` checks that text and builds `HelloJava.class`. Running `java` loads the compiled class. If you edit the greeting and only repeat the last command, Java can still print the old greeting. Recompile after each edit.

Read `public static void main(String[] args)` from the middle out. `main` names the entry method. `void` means it returns no value to the caller. `static` lets Java call it without creating a HelloJava object. `public` makes it accessible, and `String[] args` receives words supplied after the class name on the command line. In `System.out.println`, `out` is the output stream and `println` writes a value followed by a line break.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/01-first-java-program`, use the shorter commands under **Run it**.

### Example 1: HelloJava

[HelloJava.java](examples/HelloJava.java)

```java
public class HelloJava {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
        System.out.println("Today I started programming.");
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which command creates the class file, and which runs it?

[**Play HelloJava.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#HelloJava)

<details>
<summary>Watch the repeating diagram</summary>

![A Java compiler creates bytecode; the JVM runs that bytecode and prints each line in order.](../../assets/diagrams/01-first-java-program.svg)

A Java compiler creates bytecode; the JVM runs that bytecode and prints each line in order.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The source file contains the instructions you wrote.
2. javac checks and compiles the Java source.
3. A .class file containing bytecode is produced.
4. The JVM loads the compiled class and starts main.
5. The first println writes a line to the console.
6. The second println writes the next line.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/HelloJava.java
java -cp out HelloJava
```

**Output:**

```text
Hello, Java!
Today I started programming.
```

The JVM starts inside main. It executes the first print statement, then the second. Notice that println moves to the next line.

### Example 2: BillDisplay

[BillDisplay.java](examples/BillDisplay.java)

```java
public class BillDisplay {
    public static void main(String[] args) {
        System.out.println("Tea Shop");
        System.out.print("Total: ");
        System.out.println(30);
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which two pieces of output share a line?

[**Play BillDisplay.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#BillDisplay)

<details>
<summary>Watch the repeating diagram</summary>

![print keeps the next output on the same line; println ends the current line.](../../assets/diagrams/01-first-java-program-example-2.svg)

print keeps the next output on the same line; println ends the current line.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Write Tea Shop and move to the beginning of the next line.
2. print writes Total: without ending this line.
3. 30 joins Total: on the same line, then the cursor advances.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/BillDisplay.java
java -cp out BillDisplay
```

**Output:**

```text
Tea Shop
Total: 30
```

print stays on the current line; println prints and moves to the next line. This is useful when building a readable bill.

## Debug it

Replace the first `println` with `print`. Why do the messages touch?

<details>
<summary>Check your reasoning</summary>

The first call leaves the cursor after the exclamation mark. Add a space inside the first string or restore the line break.

</details>

### A common mistake

Don't put the filename extension in the java command. Compile HelloJava.java, then run HelloJava. A compiler error often includes a line number; start there rather than rewriting the entire program.

## Try it and check

From the repository root, paste the commands shown under **Run Locally**. In the local `HelloJava.java`, change the second message to `I changed this line.` Recompile and run from the same chapter folder. The first line should remain `Hello, Java!` and the second line should change. A successful compile often prints nothing. If you see the old message, check that the file was saved and compiled again.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>What does the compiler produce?</summary>

Bytecode stored in a .class file.

</details>

<details>
<summary>Where does execution begin?</summary>

Inside main.

</details>

---

[← Previous](../../START_HERE.md) · [All chapters](../../README.md) · [Next →](../02-variables-types-input/README.md)
