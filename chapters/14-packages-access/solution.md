# Worked solution — Packages, imports and access modifiers

[← Practice](practice.md) · [← Chapter](README.md)

Place a public Greeting class in a package called college and call its public sayHello method from a separate Demo class.

**Source:** [GreetingDemo.java](solutions/GreetingDemo.java) · [Greeting.java](solutions/college/Greeting.java)

#### GreetingDemo.java

```java
import college.Greeting;

public class GreetingDemo {
    public static void main(String[] args) {
        new Greeting().sayHello();
    }
}
```

#### Greeting.java

```java
package college;
public class Greeting {
    public void sayHello() {
        System.out.println("Hello, student!");
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/GreetingDemo.java solutions/college/Greeting.java
java -cp out GreetingDemo
```

**Output:**

```text
Hello, student!
```

The import identifies the class from the college package.

Now return to the challenge and try it independently.
