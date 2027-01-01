# Worked solution — Static members and encapsulation

[← Practice](practice.md) · [← Chapter](README.md)

Build a Product with private price. setPrice accepts only values greater than zero. Create a product priced 100, attempt -20, then print the price.

**Source:** [ProductDemo.java](solutions/ProductDemo.java)

#### ProductDemo.java

```java
class Product {
    private int price;

    Product(int price) {
        if (price <= 0) throw new IllegalArgumentException("Price must be positive.");
        this.price = price;
    }

    public void setPrice(int price) {
        if (price > 0) this.price = price;
    }

    public int getPrice() {
        return price;
    }
}

public class ProductDemo {
    public static void main(String[] args) {
        Product p = new Product(100);
        p.setPrice(-20);
        System.out.println(p.getPrice());
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/ProductDemo.java
java -cp out ProductDemo
```

**Output:**

```text
100
```

Invalid values are rejected instead of replacing valid state.

Now return to the challenge and try it independently.
