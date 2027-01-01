# 11. Inheritance and super

[← Previous](../10-static-encapsulation/README.md) · [All chapters](../../README.md) · [Next →](../12-polymorphism/README.md)

**Your goal** — Trace parent construction and choose inheritance or composition.

## The problem

A car and a bike are both vehicles. Both have a brand and can start, but only a car may have a boot. It is wasteful to rewrite common behavior in every vehicle class. Inheritance describes an is-a relationship.

### Reuse a common type

The extends keyword declares a subclass of another class. The superclass contains shared behavior and state; the subclass adds or specialises behavior.

A subclass object can use accessible inherited members. Constructors are not inherited. During construction, a superclass constructor runs before the subclass constructor body.

Use super(...) to invoke a superclass constructor; in Java 8 this must be the first statement in the constructor when written explicitly. If you omit it, the compiler inserts a no-argument super() call when possible. Use super.method() to call an accessible superclass implementation.

Java classes have one direct superclass. Interfaces can support multiple contracts. Use inheritance for an actual is-a relationship, not simply because two classes happen to have similar fields. A car has an engine; that is a has-a relationship (composition), not inheritance.

---

## Which part is ready first?

Creating a subclass instance begins a chain of constructor calls. The superclass constructor runs before the subclass constructor body in these examples. The superclass establishes its fields, then the subclass finishes its own setup. Both sets of fields belong to the same object.

A car can be used where a vehicle is expected, so inheritance can express that relationship. A car contains an engine. Store the engine in a field so it can be replaced independently. To check your design, describe what a caller expects from the parent and ask if every child can meet it.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/11-inheritance`, use the shorter commands under **Run it**.

### Example 1: VehicleDemo

[VehicleDemo.java](examples/VehicleDemo.java)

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

<!-- course-visual:start -->
**Predict before watching.** Which behavior does the car inherit?

[**Play VehicleDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#VehicleDemo)

<details>
<summary>Watch the repeating diagram</summary>

![Car passes Tata to super(brand); the inherited start method and Car's own openBoot run on the same object.](../../assets/diagrams/11-inheritance.svg)

Car passes Tata to super(brand); the inherited start method and Car's own openBoot run on the same object.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create a Car object and pass Tata to its constructor.
2. Car delegates initialization of the inherited field to Vehicle.
3. Vehicle's constructor initializes the brand field in this Car object.
4. Invoke start inherited from Vehicle on the Car object.
5. Read the inherited brand and print Tata started.
6. Invoke the behavior declared directly by Car.
7. Print Boot opened from the Car method.

</details>
<!-- course-visual:end -->

**Run it**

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

[ConstructionOrder.java](examples/ConstructionOrder.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Which constructor runs first?

[**Play ConstructionOrder.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ConstructionOrder)

<details>
<summary>Watch the repeating diagram</summary>

![new StudentPerson invokes Person's constructor first, then completes StudentPerson's constructor.](../../assets/diagrams/11-inheritance-example-2.svg)

new StudentPerson invokes Person's constructor first, then completes StudentPerson's constructor.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Allocation begins; enter the StudentPerson constructor.
2. Before executing the child body, call the parent constructor.
3. Person's constructor prints first.
4. The parent returns; StudentPerson prints next.
5. Both constructors have finished; the object is initialized.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

Why can a subclass fail to compile when the parent only has a constructor taking a name?

<details>
<summary>Check your reasoning</summary>

The implicit call needs a no-argument parent constructor. Supply the required name using an explicit super call.

</details>

### A common mistake

Private superclass fields cannot be directly accessed by subclass code. Use a well-designed superclass operation or suitable accessor. Do not extend Engine just because Car uses one.

## Try it and check

Write down each constructor message before you run `ConstructionOrder`. Confirm that the parent constructor completes before the child constructor body. Then compare these two relationships. A laptop can be treated as a device. A laptop contains a battery. Decide which is a candidate for inheritance and which can be a field.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../10-static-encapsulation/README.md) · [All chapters](../../README.md) · [Next →](../12-polymorphism/README.md)
