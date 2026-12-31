# 13. Abstraction and interfaces

[← Polymorphism, override, Object and final](../12-polymorphism/README.md) · [Course index](../../README.md) · [Packages, imports and access modifiers →](../14-packages-access/README.md)

## Let's understand it first

When you pay at a supermarket, you only need to know that the payment terminal accepts the payment. You do not need to know its internal network communication. Good code exposes what can be done and hides unnecessary implementation detail.

<!-- course-visual:start -->
**Predict before watching.** Which implementation computes the area?

<details>
<summary>Watch ShapeDemo.java step by step</summary>

![The abstract Shape reference points to a Square(4); display calls the concrete area implementation and prints 16.](../../assets/diagrams/13-abstraction-interfaces.svg)

The abstract Shape reference points to a Square(4); display calls the concrete area implementation and prints 16.

</details>

[Open the offline player file](../../docs/index.html#ShapeDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Abstract classes

An abstract class cannot be instantiated directly. It can contain fields, constructors, concrete methods and abstract methods. An abstract method declares a required operation without a body. A concrete subclass must provide implementations of inherited abstract methods unless they are already implemented.

### Interfaces describe capabilities

An interface declares a contract that implementing classes agree to follow. A class implements an interface and can implement multiple interfaces. Interface abstract methods are public, so implementations must be public too. Interfaces can also have default and static methods (Java 8 and later).

Choose an abstract class when related subclasses share state or substantial implementation. Choose an interface when you want a capability or contract that different kinds of classes can implement.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: ShapeDemo

**Source:** [ShapeDemo.java](examples/ShapeDemo.java)

#### ShapeDemo.java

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

**Run from this chapter's folder:**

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

**Source:** [DeliveryDemo.java](examples/DeliveryDemo.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which method handles the book order?

<details>
<summary>Watch DeliveryDemo.java step by step</summary>

![A Deliverable reference works with either class without needing to know how each delivery is implemented.](../../assets/diagrams/13-abstraction-interfaces-example-2.svg)

A Deliverable reference works with either class without needing to know how each delivery is implemented.

</details>

[Open the offline player file](../../docs/index.html#DeliveryDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### DeliveryDemo.java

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

**Run from this chapter's folder:**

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

## A common mistake

Do not instantiate an abstract class or an interface using new directly. Instantiate a concrete implementation. An interface method implementation cannot reduce public access.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Polymorphism, override, Object and final](../12-polymorphism/README.md) · [Course index](../../README.md) · [Packages, imports and access modifiers →](../14-packages-access/README.md)
