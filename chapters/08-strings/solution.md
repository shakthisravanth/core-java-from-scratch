# Worked solution — Strings and StringBuilder

[← Practice](practice.md) · [← Chapter](README.md)

Given the text java, count how many times the letter a appears.

**Source:** [LetterCount.java](solutions/LetterCount.java)

#### LetterCount.java

```java
public class LetterCount {
    public static void main(String[] args) {
        String word = "java";
        int count = 0;
        for (int i = 0; i < word.length(); i++) {
            if (word.charAt(i) == 'a') count++;
        }
        System.out.println(count);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/LetterCount.java
java -cp out LetterCount
```

**Output:**

```text
2
```

charAt returns a char, so comparing it with a char literal using == is appropriate.

Now return to the challenge and try it independently.
