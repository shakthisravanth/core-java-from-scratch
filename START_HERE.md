# Start here: your first step towards Java

You do not need any programming experience to begin this repository. Set up the tools, write one small program, and take the next chapter only after you can explain what the previous program does.

## Download the course

On GitHub choose **Code → Download ZIP** and extract it. Open the folder containing `chapters` and `START_HERE.md`. In VS Code choose **File → Open Folder**, then **Terminal → New Terminal**. Alternatively, open Terminal or PowerShell in that folder. Run `ls` to check that you see `chapters`.

## Animation controls

[Open the player](https://shakthisravanth.github.io/core-java-from-scratch/player.html#HelloJava) or open `docs/player.html` in the extracted course. Select a program and predict the output. **Next** shows one completed step. **Replay step** repeats the movement once. Choose **Play** to follow the whole example. The player uses recorded examples. Edit the Java file and compile it again to test your own changes.

## 1. What you need

- A Java Development Kit (JDK), preferably JDK 17, 21 or 25 (current long-term support releases). A runtime alone may be missing development tools.
- A text editor or an IDE.
- A terminal or command prompt.

If you need a JDK, visit [Eclipse Temurin](https://adoptium.net/temurin/releases/), choose JDK 21 for your system and install it. Reopen the terminal after installation.

Verify your installation:

```bash
java -version
javac -version
```

Both commands should return a version. If javac is not found, ensure a JDK is installed and its bin directory is configured in your PATH, then reopen the terminal.

## 2. Create and run a Java program

Open a new terminal in this repository and move into the first chapter:

```bash
cd chapters/01-first-java-program
javac -d out examples/HelloJava.java
java -cp out HelloJava
```

A successful compile can finish silently. The second command that starts with `java ` prints

```text
Hello, Java!
Today I started programming.
```

Change the second message inside the quotation marks in `examples/HelloJava.java`, save, and repeat the compile and run commands. If the old message appears, check that you saved and recompiled. Run `cd ../..` to return to the course root before choosing the next chapter.

The -d out option places generated class files in an out folder (created as needed). The -cp out option tells Java where those classes are. Notice that the java command uses the class name, not the .java filename.

If you have JDK 11 or later, a standalone single-source example without external source dependencies can also be launched directly, for example:

```bash
java examples/HelloJava.java
```

The compile-then-run method works for all repository examples, including the packages lesson. Use the commands provided with each program.

## 3. When the program does not run

| Message or symptom | Check |
| :--- | :--- |
| javac not found | Is a JDK installed and available on PATH? |
| class is public, should be declared in a file named ... | Does the filename exactly match the public class? |
| cannot find symbol | Check spelling, case, imports and variable scope. |
| ';' expected | Inspect the indicated line and the line immediately before it. |
| Could not find or load main class | Use the correct class name, package name and classpath. |
| Program runs but answer is wrong | Dry-run the logic with one small input. |

A compilation error means Java could not compile the program. A runtime exception occurs during execution. A logical error occurs when the program runs but gives an incorrect result. These are three different situations.

## 4. The habit that matters

Before typing code, write three things:

- What values will come in?
- What steps should happen?
- What answer should come out?

After writing code, test one normal case, one boundary case, and an invalid case when relevant. Never copy a program without understanding why each line exists.

Start with [Chapter 01 — Your first Java program](chapters/01-first-java-program/README.md).
