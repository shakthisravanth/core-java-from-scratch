# 14. Packages, imports and access modifiers

[← Previous](../13-abstraction-interfaces/README.md) · [All chapters](../../README.md) · [Next →](../15-exceptions/README.md)

**Your goal** — Connect a package name to its source path and classpath root.

## The problem

A college keeps student files, staff files and accounts files in separate sections. Large Java applications organise related classes in packages in much the same way. Packages help avoid naming conflicts and control accessibility.

### Organising source files

A package statement names a class's package. Keep the directory hierarchy aligned with that name. An import lets you refer to another accessible type using its simple name, instead of its fully qualified name.

A top-level public class is visible across packages. A top-level class without public is package-private. Members have four common access levels:

| Modifier | Same class | Same package | Subclass in another package | Other package |
| --- | --- | --- | --- | --- |
| public | Yes | Yes | Yes | Yes |
| protected | Yes | Yes | Yes, through permitted subclass access | No |
| no modifier (package-private) | Yes | Yes | No | No |
| private | Yes | No | No | No |

The table assumes ordinary accessible classes and straightforward member access. Protected access across packages is not a general permit to access a member on any arbitrary superclass object.

Compile a package program with -d out to place class files in package directories. Run it using its fully qualified class name when the main class itself is in a package.

---

## Where does Java look for a class?

The declaration `package training;` gives Course the full name training.Course. The import lets another file use the shorter name Course. Compiling with `-d out` creates the package directories under out. Check for `out/training/Course.class` after compilation.

The classpath points at the folder above training. Java appends the package path when looking for the class. Imports help the compiler resolve names. Access modifiers still govern whether the caller can use a field, method or constructor.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/14-packages-access`, use the shorter commands under **Run it**.

### Example 1: PackageDemo

[PackageDemo.java](examples/PackageDemo.java) · [Course.java](examples/training/Course.java)

#### PackageDemo.java

```java
import training.Course;

public class PackageDemo {
    public static void main(String[] args) {
        Course c = new Course("Core Java");
        c.display();
    }
}
```

#### Course.java

```java
package training;

public class Course {
    private String name;

    public Course(String name) {
        this.name = name;
    }

    public void display() {
        System.out.println("Course: " + name);
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Where can the private field be read?

[**Play PackageDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#PackageDemo)

<details>
<summary>Watch the repeating diagram</summary>

![The import resolves Course from training; its private name is initialized inside Course and read through display().](../../assets/diagrams/14-packages-access.svg)

The import resolves Course from training; its private name is initialized inside Course and read through display().

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The import lets PackageDemo use the simple class name Course.
2. Call Course's public constructor with the name Core Java.
3. Code inside Course sets the private field.
4. The public display method is accessible from PackageDemo.
5. Course itself can read its private field and print the result.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/PackageDemo.java examples/training/Course.java
java -cp out PackageDemo
```

**Output:**

```text
Course: Core Java
```

Course lives in the training package. The public constructor and method allow the default-package demo to create and use it. The field remains private.

### Example 2: AccessDemo

[AccessDemo.java](examples/AccessDemo.java)

#### AccessDemo.java

```java
class LocalDetails {
    private String secret = "internal";
    String department = "Training";
    public String getSecret() {
        return secret;
    }
}

public class AccessDemo {
    public static void main(String[] args) {
        LocalDetails d = new LocalDetails();
        System.out.println(d.department);
        System.out.println(d.getSecret());
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which method gives the caller access?

[**Play AccessDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AccessDemo)

<details>
<summary>Watch the repeating diagram</summary>

![AccessDemo reads department directly and obtains the private secret only through getSecret().](../../assets/diagrams/14-packages-access-example-2.svg)

AccessDemo reads department directly and obtains the private secret only through getSecret().

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create LocalDetails. Both fields are initialized in the object.
2. The caller is in the same package, so department is accessible.
3. Use the public getter rather than directly accessing private secret.
4. Inside LocalDetails, the method can read secret and return its value.
5. The caller prints the returned value, internal.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/AccessDemo.java
java -cp out AccessDemo
```

**Output:**

```text
Training
internal
```

LocalDetails.department has package-private access and the two classes are in the same package. The private field is reached through an accessible method.

## Debug it

Why can an imported class still reject access to a private field?

<details>
<summary>Check your reasoning</summary>

Importing resolves the type name. Read the value through an accessible method supplied by the class.

</details>

### A common mistake

A package statement is not the same as import. The package declares where a type belongs; import lets you refer to a type defined elsewhere. Keep public class names and file names aligned.

## Try it and check

Before compiling, locate both Java files.

```text
examples/
├── PackageDemo.java
└── training/
    └── Course.java
```

The compiler receives both files. It writes `PackageDemo.class` at the top of `out/` and `Course.class` under `out/training/`. In the lab, advance into the companion file and check that the file picker and highlighted line follow the call.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>What does import do?</summary>

Allows an accessible type to be named by its simple name.

</details>

<details>
<summary>What access is used when no modifier is written?</summary>

Package-private.

</details>

---

[← Previous](../13-abstraction-interfaces/README.md) · [All chapters](../../README.md) · [Next →](../15-exceptions/README.md)
