# 14. Packages, imports and access modifiers

[← Abstraction and interfaces](../13-abstraction-interfaces/README.md) · [Course index](../../README.md) · [Exception handling →](../15-exceptions/README.md)

## Let's understand it first

A college keeps student files, staff files and accounts files in separate sections. Large Java applications organise related classes in packages in much the same way. Packages help avoid naming conflicts and control accessibility.

<!-- course-visual:start -->
**Predict before watching.** Where can the private field be read?

<details>
<summary>Watch PackageDemo.java step by step</summary>

![The import resolves Course from training; its private name is initialized inside Course and read through display().](../../assets/diagrams/14-packages-access.svg)

The import resolves Course from training; its private name is initialized inside Course and read through display().

</details>

[Open the offline player file](../../docs/index.html#PackageDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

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

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: PackageDemo

**Source:** [PackageDemo.java](examples/PackageDemo.java) · [Course.java](examples/training/Course.java)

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

**Run from this chapter's folder:**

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

**Source:** [AccessDemo.java](examples/AccessDemo.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which method gives the caller access?

<details>
<summary>Watch AccessDemo.java step by step</summary>

![AccessDemo reads department directly and obtains the private secret only through getSecret().](../../assets/diagrams/14-packages-access-example-2.svg)

AccessDemo reads department directly and obtains the private secret only through getSecret().

</details>

[Open the offline player file](../../docs/index.html#AccessDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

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

**Run from this chapter's folder:**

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

## A common mistake

A package statement is not the same as import. The package declares where a type belongs; import lets you refer to a type defined elsewhere. Keep public class names and file names aligned.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Abstraction and interfaces](../13-abstraction-interfaces/README.md) · [Course index](../../README.md) · [Exception handling →](../15-exceptions/README.md)
