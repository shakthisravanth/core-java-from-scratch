# Worked solution — Operators and type conversion

[← Practice](practice.md) · [← Chapter](README.md)

Two friends order 3 sandwiches at Rs. 70 each and get a Rs. 20 discount. Print the bill and each person's share.

**Source:** [CafeShare.java](solutions/CafeShare.java)

#### CafeShare.java

```java
public class CafeShare {
    public static void main(String[] args) {
        int total = 3 * 70 - 20;
        double share = (double) total / 2;
        System.out.println("Bill: " + total);
        System.out.println("Each pays: " + share);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/CafeShare.java
java -cp out CafeShare
```

**Output:**

```text
Bill: 190
Each pays: 95.0
```

The calculation keeps the total as a whole number, then divides in decimal.

Now return to the challenge and try it independently.
