# 13. Abstraction and interfaces

[← Previous](../12-polymorphism/README.md) · [All chapters](../../README.md) · [Next →](../14-packages-access/README.md)

**Your goal** — Represent a shared operation with an abstract class or interface.

## The problem

When you pay at a supermarket, you only need to know that the payment terminal accepts the payment. You do not need to know its internal network communication. Good code exposes what can be done and hides unnecessary implementation detail.

### Abstract classes

An abstract class cannot be instantiated directly. It can contain fields, constructors, concrete methods and abstract methods. An abstract method declares a required operation without a body. A concrete subclass must provide implementations of inherited abstract methods unless they are already implemented.

### Interfaces describe capabilities

An interface declares a contract that implementing classes agree to follow. A class implements an interface and can implement multiple interfaces. Interface abstract methods are public, so implementations must be public too. Interfaces can also have default and static methods (Java 8 and later).

Choose an abstract class when related subclasses share state or substantial implementation. Choose an interface when you want a capability or contract that different kinds of classes can implement.

---

## What should the caller depend on?

A delivery desk only needs to call deliver. The food order and the book order can each decide how to perform that action. A variable of type Deliverable lets the desk work with either implementation. To add a parcel, implement the same operation and pass the parcel to the desk.

An abstract class is useful when related objects need common construction or fields as well as a required operation. A class can implement several interfaces and extend one superclass. Choose the smallest contract that expresses what the caller needs.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/13-abstraction-interfaces`, use the shorter commands under **Run it**.

### Example 1: ShapeDemo

[ShapeDemo.java](examples/ShapeDemo.java)

```java
abstract class Shape {
    abstract int area();

    void display() {
        System.out.println("Area: " + area());
    }
}

class Square extends Shape {
    private int side;

    Square(int side) {
        this.side = side;
    }

    @Override
    int area() {
        return side * side;
    }
}

public class ShapeDemo {
    public static void main(String[] args) {
        Shape shape = new Square(4);
        shape.display();
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which implementation computes the area?

[**Play ShapeDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ShapeDemo)

<details>
<summary>Watch the repeating diagram</summary>

![The abstract Shape reference points to a Square(4); display calls the concrete area implementation and prints 16.](../../assets/diagrams/13-abstraction-interfaces.svg)

The abstract Shape reference points to a Square(4); display calls the concrete area implementation and prints 16.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Instantiate Square, the concrete subclass of abstract Shape.
2. Initialize the Square's private side field to 4.
3. Run the concrete inherited display method.
4. display calls abstract area(); runtime dispatch selects Square.area().
5. Square computes side × side = 4 × 4 = 16.
6. The returned 16 is included in the output.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/ShapeDemo.java
java -cp out ShapeDemo
```

**Output:**

```text
Area: 16
```

Shape provides the shared display method. Square supplies area because only it knows how to calculate its own area.

### Example 2: DeliveryDemo

[DeliveryDemo.java](examples/DeliveryDemo.java)

```java
interface Deliverable {
    void deliver();
}

class FoodOrder implements Deliverable {
    @Override
    public void deliver() {
        System.out.println("Deliver food");
    }
}

class BookOrder implements Deliverable {
    @Override
    public void deliver() {
        System.out.println("Deliver book");
    }
}

public class DeliveryDemo {
    public static void main(String[] args) {
        Deliverable d = new FoodOrder();
        d.deliver();
        d = new BookOrder();
        d.deliver();
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which method handles the book order?

[**Play DeliveryDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#DeliveryDemo)

<details>
<summary>Watch the repeating diagram</summary>

![A Deliverable reference works with either class without needing to know how each delivery is implemented.](../../assets/diagrams/13-abstraction-interfaces-example-2.svg)

A Deliverable reference works with either class without needing to know how each delivery is implemented.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create FoodOrder and assign its reference to Deliverable d.
2. Invoke the implementation belonging to FoodOrder.
3. FoodOrder supplies its own delivery behavior.
4. Point the same interface reference at BookOrder.
5. The same interface call now reaches BookOrder.
6. BookOrder supplies its own output.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/DeliveryDemo.java
java -cp out DeliveryDemo
```

**Output:**

```text
Deliver food
Deliver book
```

Both classes support delivery through the same contract. This lets the caller work with different implementations without changing how it invokes deliver.

## Debug it

Why can an implementation of deliver fail when its method has no public modifier?

<details>
<summary>Check your reasoning</summary>

An interface method like deliver is public. Its implementation must keep that access level.

</details>

### A common mistake

Do not instantiate an abstract class or an interface using new directly. Instantiate a concrete implementation. An interface method implementation cannot reduce public access.

## Try it and check

Suppose a circle and a square both expose `area()`, and delivery orders expose `deliver()`. Choose an abstract class when closely related types need shared state or an implementation. Choose an interface to express an operation different types can implement. Explain how a method that takes the interface can accept a new implementation without changing the caller.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Can we directly instantiate an abstract class?</summary>

No.

</details>

<details>
<summary>Can a class implement several interfaces?</summary>

Yes.

</details>

---

[← Previous](../12-polymorphism/README.md) · [All chapters](../../README.md) · [Next →](../14-packages-access/README.md)
