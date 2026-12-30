# Worked solution — Classes, objects and constructors

[← Practice](practice.md) · [← Chapter](README.md)

Create a class Book with title, price, a constructor and a display method. Create one book called Java Basics priced at 250.

**Source:** [BookDemo.java](solutions/BookDemo.java)

#### BookDemo.java

```java
class Book {
    String title;
    int price;

    Book(String title, int price) {
        this.title = title;
        this.price = price;
    }

    void display() {
        System.out.println(title + ": " + price);
    }
}

public class BookDemo {
    public static void main(String[] args) {
        Book b = new Book("Java Basics", 250);
        b.display();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/BookDemo.java
java -cp out BookDemo
```

**Output:**

```text
Java Basics: 250
```

Book represents a type. b is a reference to one book object.

Now return to the challenge and try it independently.
