<div align="center">

<img src="assets/banner.svg" alt="Core Java From Scratch" width="900">

**A beginner-first Java learning journey by J Shakthi Sravanth**

Java Backend Developer · Technical Trainer & Mentor

**24 Chapters · 48 Visual Walkthroughs · 72 Tested Programs**

[Start Learning](START_HERE.md) · [Course Contents](#learning-path) · [Quick Reference](QUICK_REFERENCE.md)

</div>

---

## Explore the animations

[Download the interactive player](https://raw.githubusercontent.com/shakthisravanth/core-java-from-scratch/main/docs/index.html) or open `docs/index.html` in the extracted course. Save the file as HTML and open it in your browser. Try ClassMarks and step through the four stores before playing the traversal.

## Welcome

If this is your first programming language, you are in the right place.

You do not need to memorise hundreds of lines of code. Start by understanding what a program is asking the computer to do. We will use everyday situations — shopping bills, classrooms, wallets, ticket counters and student records — so each concept has a reason to exist.

This repository takes you from your first Java program to object-oriented programming, error handling, file handling, multithreading, generics and the Collections Framework. The examples are deliberately small. Once the fundamentals are clear, larger projects become much easier to understand.

**24 chapters · 48 explained examples · 24 worked practice problems · 24 independent challenges · 1 integrated mini project**

## How to study

1. Start with [Start Here](START_HERE.md) and run your first program.
2. Follow the chapters in sequence. Each chapter introduces the concept before its code.
3. Follow the visual walkthrough one step at a time. Read the example, predict the output, then execute it yourself.
4. Change the program without copying a solution. This is where understanding grows.
5. Complete the practice problem, check the worked solution and attempt the independent challenge.
6. Use the [Quick Reference](QUICK_REFERENCE.md) for revision, not as a substitute for practice.

You can read the whole course directly on GitHub. Every chapter has an animated concept walkthrough to help you see what changes at each step — values, objects, threads or collections. You can read the diagram even when animation is disabled. Each example is also available as a standalone Java source file.

---

## Learning path

### Start from zero

Write simple programs and develop a clear programming mindset.

| Chapter | Learn | Practice |
| :--- | :--- | :--- |
| 01 | [Your first Java program](chapters/01-first-java-program/README.md) | [Try it](chapters/01-first-java-program/practice.md) |
| 02 | [Variables, data types and user input](chapters/02-variables-types-input/README.md) | [Try it](chapters/02-variables-types-input/practice.md) |
| 03 | [Operators and type conversion](chapters/03-operators-conversion/README.md) | [Try it](chapters/03-operators-conversion/practice.md) |
| 04 | [Decision making: if, else and switch](chapters/04-conditions/README.md) | [Try it](chapters/04-conditions/practice.md) |
| 05 | [Loops: repeating work without repeating code](chapters/05-loops/README.md) | [Try it](chapters/05-loops/practice.md) |
| 06 | [Methods: break a problem into smaller tasks](chapters/06-methods/README.md) | [Try it](chapters/06-methods/practice.md) |
| 07 | [Arrays: storing several values under one name](chapters/07-arrays/README.md) | [Try it](chapters/07-arrays/practice.md) |
| 08 | [Strings and StringBuilder](chapters/08-strings/README.md) | [Try it](chapters/08-strings/practice.md) |

### Think in objects

Understand how real-world entities become classes, objects and contracts.

| Chapter | Learn | Practice |
| :--- | :--- | :--- |
| 09 | [Classes, objects and constructors](chapters/09-classes-objects/README.md) | [Try it](chapters/09-classes-objects/practice.md) |
| 10 | [Static members and encapsulation](chapters/10-static-encapsulation/README.md) | [Try it](chapters/10-static-encapsulation/practice.md) |
| 11 | [Inheritance and super](chapters/11-inheritance/README.md) | [Try it](chapters/11-inheritance/practice.md) |
| 12 | [Polymorphism, override, Object and final](chapters/12-polymorphism/README.md) | [Try it](chapters/12-polymorphism/practice.md) |
| 13 | [Abstraction and interfaces](chapters/13-abstraction-interfaces/README.md) | [Try it](chapters/13-abstraction-interfaces/practice.md) |
| 14 | [Packages, imports and access modifiers](chapters/14-packages-access/README.md) | [Try it](chapters/14-packages-access/practice.md) |

### Make programs reliable

Handle input errors, work with files, understand threads and use generic types.

| Chapter | Learn | Practice |
| :--- | :--- | :--- |
| 15 | [Exception handling](chapters/15-exceptions/README.md) | [Try it](chapters/15-exceptions/practice.md) |
| 16 | [Reading and writing text files](chapters/16-file-handling/README.md) | [Try it](chapters/16-file-handling/practice.md) |
| 17 | [Multithreading fundamentals](chapters/17-threads/README.md) | [Try it](chapters/17-threads/practice.md) |
| 18 | [Wrapper classes and generics](chapters/18-wrappers-generics/README.md) | [Try it](chapters/18-wrappers-generics/practice.md) |

### Choose collections with confidence

Store, search, process, order and combine data using the Java Collections Framework.

| Chapter | Learn | Practice |
| :--- | :--- | :--- |
| 19 | [Collections framework and Lists](chapters/19-collections-lists/README.md) | [Try it](chapters/19-collections-lists/practice.md) |
| 20 | [Sets: uniqueness and ordering](chapters/20-sets/README.md) | [Try it](chapters/20-sets/practice.md) |
| 21 | [Queue, Deque and PriorityQueue](chapters/21-queues-deques/README.md) | [Try it](chapters/21-queues-deques/practice.md) |
| 22 | [Maps: key-value pairs and frequency](chapters/22-maps/README.md) | [Try it](chapters/22-maps/practice.md) |
| 23 | [Iterators, sorting and choosing a collection](chapters/23-iterate-and-sort/README.md) | [Try it](chapters/23-iterate-and-sort/practice.md) |
| 24 | [Mini project: Student Registry](chapters/24-mini-project/README.md) | [Try it](chapters/24-mini-project/practice.md) |


---

## Run the code

Use a JDK, preferably JDK 17, 21 or 25 (current long-term support releases). The source examples use Java 8-compatible language and library features.

Compile and run from the first chapter's directory:

```bash
cd chapters/01-first-java-program
javac -d out examples/HelloJava.java
java -cp out HelloJava
```

If you prefer an IDE, open one chapter or one standalone example at a time. The examples are independent programs, not pieces of a single Java application.

For contributors or instructors, [run the automated example checker](tools/README.md) or [update the visual walkthroughs](tools/VISUALS.md).

## A word before you begin

Do not measure your progress by how many topics you have read. Measure it by how clearly you can explain a concept, predict an output and write a small program without copying.

Happy coding!

**J Shakthi Sravanth** · [GitHub](https://github.com/shakthisravanth)
