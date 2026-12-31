# 09. Classes, objects and constructors

[← Strings and StringBuilder](../08-strings/README.md) · [Course index](../../README.md) · [Static members and encapsulation →](../10-static-encapsulation/README.md)

## Let's understand it first

Think about the student admission form used in a college. The form has a common design: name, roll number and course. Every student has different values. A class describes the design; each student admitted is a separate object.

<!-- course-visual:start -->
**Predict before watching.** Which fields belong to the second student?

<details>
<summary>Watch StudentDemo.java step by step</summary>

![new Student creates two distinct objects. Each introduce call reads the fields of its receiver.](../../assets/diagrams/09-classes-objects.svg)

new Student creates two distinct objects. Each introduce call reads the fields of its receiver.

</details>

[Open the offline player file](../../docs/index.html#StudentDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### From class to object

A class defines fields (state) and methods (behavior). An object is an instance of a class created with new. A reference variable lets you access that object.

A constructor initialises a new object. It has the same name as the class and no return type, not even void. If a class declares no constructors, the compiler supplies a no-argument default constructor. Once you declare a constructor, that automatic one is not supplied.

The this keyword refers to the current object. It helps distinguish a field from a method or constructor parameter with the same name.

Two references can point to the same object. Changing that object's field through one reference can be observed through the other. When an object is no longer reachable, it can become eligible for garbage collection; Java does not promise exactly when it will be collected.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: StudentDemo

**Source:** [StudentDemo.java](examples/StudentDemo.java)

#### StudentDemo.java

```java
class Student {
    String name;
    int rollNo;

    Student(String name, int rollNo) {
        this.name = name;
        this.rollNo = rollNo;
    }

    void introduce() {
        System.out.println(rollNo + ": " + name);
    }
}

public class StudentDemo {
    public static void main(String[] args) {
        Student s1 = new Student("Anu", 101);
        Student s2 = new Student("Ravi", 102);
        s1.introduce();
        s2.introduce();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/StudentDemo.java
java -cp out StudentDemo
```

**Output:**

```text
101: Anu
102: Ravi
```

new creates two different Student objects. Each constructor gives that object's fields their initial values. introduce uses the fields of the object on which it is called.

### Example 2: BankAccountReference

**Source:** [BankAccountReference.java](examples/BankAccountReference.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which balance will the first reference see?

<details>
<summary>Watch BankAccountReference.java step by step</summary>

![b = a does not create another object; depositing through b changes the balance observed through a.](../../assets/diagrams/09-classes-objects-example-2.svg)

b = a does not create another object; depositing through b changes the balance observed through a.

</details>

[Open the offline player file](../../docs/index.html#BankAccountReference) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### BankAccountReference.java

```java
class Account {
    int balance;

    Account(int balance) {
        this.balance = balance;
    }

    void deposit(int amount) {
        balance += amount;
    }
}

public class BankAccountReference {
    public static void main(String[] args) {
        Account a = new Account(100);
        Account b = a;
        b.deposit(50);
        System.out.println(a.balance);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/BankAccountReference.java
java -cp out BankAccountReference
```

**Output:**

```text
150
```

b = a copies the reference, not the Account object. Both variables refer to the same Account. Depositing through b changes the object that a can also see.

## A common mistake

A constructor is not a normal method and does not return anything. Do not add void before its name. Setting two references equal does not create a second object.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>What is a class?</summary>

A definition of a type with its state and behavior.

</details>

<details>
<summary>Does b = a create a new object?</summary>

No. It copies a reference value.

</details>

---

[← Strings and StringBuilder](../08-strings/README.md) · [Course index](../../README.md) · [Static members and encapsulation →](../10-static-encapsulation/README.md)
