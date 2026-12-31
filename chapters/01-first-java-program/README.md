# 01. Your first Java program

[← Start here](../../START_HERE.md) · [Course index](../../README.md) · [Variables, data types and user input →](../02-variables-types-input/README.md)

## Let's understand it first

Imagine giving instructions to a friend: open the shop, greet the customer, and display the price. A program is a set of instructions for a computer. We are going to start by asking Java to display one message. Nothing more.

<!-- course-visual:start -->
**Predict before watching.** Which command creates the class file, and which runs it?

<details>
<summary>Watch HelloJava.java step by step</summary>

![A Java compiler creates bytecode; the JVM runs that bytecode and prints each line in order.](../../assets/diagrams/01-first-java-program.svg)

A Java compiler creates bytecode; the JVM runs that bytecode and prints each line in order.

</details>

[Open the offline player file](../../docs/index.html#HelloJava) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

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

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: HelloJava

**Source:** [HelloJava.java](examples/HelloJava.java)

#### HelloJava.java

```java
public class HelloJava {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
        System.out.println("Today I started programming.");
    }
}
```

**Run from this chapter's folder:**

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

**Source:** [BillDisplay.java](examples/BillDisplay.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which two pieces of output share a line?

<details>
<summary>Watch BillDisplay.java step by step</summary>

![print keeps the next output on the same line; println ends the current line.](../../assets/diagrams/01-first-java-program-example-2.svg)

print keeps the next output on the same line; println ends the current line.

</details>

[Open the offline player file](../../docs/index.html#BillDisplay) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### BillDisplay.java

```java
public class BillDisplay {
    public static void main(String[] args) {
        System.out.println("Tea Shop");
        System.out.print("Total: ");
        System.out.println(30);
    }
}
```

**Run from this chapter's folder:**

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

## A common mistake

Don't put the filename extension in the java command. Compile HelloJava.java, then run HelloJava. A compiler error often includes a line number; start there rather than rewriting the entire program.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Start here](../../START_HERE.md) · [Course index](../../README.md) · [Variables, data types and user input →](../02-variables-types-input/README.md)
