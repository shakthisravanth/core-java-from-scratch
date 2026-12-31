# 11. Inheritance and super

[← Static members and encapsulation](../10-static-encapsulation/README.md) · [Course index](../../README.md) · [Polymorphism, override, Object and final →](../12-polymorphism/README.md)

## Let's understand it first

A car and a bike are both vehicles. Both have a brand and can start, but only a car may have a boot. It is wasteful to rewrite common behavior in every vehicle class. Inheritance describes an is-a relationship.

<!-- course-visual:start -->
**Predict before watching.** Which behavior does the car inherit?

<details>
<summary>Watch VehicleDemo.java step by step</summary>

![Car passes Tata to super(brand); the inherited start method and Car's own openBoot run on the same object.](../../assets/diagrams/11-inheritance.svg)

Car passes Tata to super(brand); the inherited start method and Car's own openBoot run on the same object.

</details>

[Open the offline player file](../../docs/index.html#VehicleDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Reuse a common type

The extends keyword declares a subclass of another class. The superclass contains shared behavior and state; the subclass adds or specialises behavior.

A subclass object can use accessible inherited members. Constructors are not inherited. During construction, a superclass constructor runs before the subclass constructor body.

Use super(...) to invoke a superclass constructor; in Java 8 this must be the first statement in the constructor when written explicitly. If you omit it, the compiler inserts a no-argument super() call when possible. Use super.method() to call an accessible superclass implementation.

Java classes have one direct superclass. Interfaces can support multiple contracts. Use inheritance for an actual is-a relationship, not simply because two classes happen to have similar fields. A car has an engine; that is a has-a relationship (composition), not inheritance.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: VehicleDemo

**Source:** [VehicleDemo.java](examples/VehicleDemo.java)

#### VehicleDemo.java

```java
class Vehicle {
    String brand;

    Vehicle(String brand) {
        this.brand = brand;
    }

    void start() {
        System.out.println(brand + " started");
    }
}

class Car extends Vehicle {
    Car(String brand) {
        super(brand);
    }

    void openBoot() {
        System.out.println("Boot opened");
    }
}

public class VehicleDemo {
    public static void main(String[] args) {
        Car car = new Car("Tata");
        car.start();
        car.openBoot();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/VehicleDemo.java
java -cp out VehicleDemo
```

**Output:**

```text
Tata started
Boot opened
```

Car is a Vehicle. super(brand) passes its brand to the Vehicle constructor; the Car object then uses inherited start and its own openBoot method.

### Example 2: ConstructionOrder

**Source:** [ConstructionOrder.java](examples/ConstructionOrder.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which constructor runs first?

<details>
<summary>Watch ConstructionOrder.java step by step</summary>

![new StudentPerson invokes Person's constructor first, then completes StudentPerson's constructor.](../../assets/diagrams/11-inheritance-example-2.svg)

new StudentPerson invokes Person's constructor first, then completes StudentPerson's constructor.

</details>

[Open the offline player file](../../docs/index.html#ConstructionOrder) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### ConstructionOrder.java

```java
class Person {
    Person() {
        System.out.println("Person constructor");
    }
}

class StudentPerson extends Person {
    StudentPerson() {
        super();
        System.out.println("Student constructor");
    }
}

public class ConstructionOrder {
    public static void main(String[] args) {
        new StudentPerson();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/ConstructionOrder.java
java -cp out ConstructionOrder
```

**Output:**

```text
Person constructor
Student constructor
```

Constructing the student first initialises the Person part. The subclass constructor body runs afterwards.

## A common mistake

Private superclass fields cannot be directly accessed by subclass code. Use a well-designed superclass operation or suitable accessor. Do not extend Engine just because Car uses one.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Are constructors inherited?</summary>

No.

</details>

<details>
<summary>Which constructor body runs first: parent or child?</summary>

The parent constructor body.

</details>

---

[← Static members and encapsulation](../10-static-encapsulation/README.md) · [Course index](../../README.md) · [Polymorphism, override, Object and final →](../12-polymorphism/README.md)
