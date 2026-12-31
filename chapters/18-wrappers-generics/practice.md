# Practice — Wrapper classes and generics

[← Chapter](README.md)

## Practice problem

Write a generic method display that takes any reference type and prints it. Call it with a name and a mark.

**Expected output**

```text
Anu
88
```

Write your own program first. When you are ready, [check the worked solution](solution.md).

## Independent challenge

Create a generic `Holder<T>` that accepts its value through a constructor. Instantiate it with String and Double.

### Check your work

Try passing an integer to `Holder<String>`. Explain the compile-time failure.

Write down your prediction, run the program and explain the first place where the result differs.

## Mini project · Last ticket

Create one shared ticket counter with a synchronized booking method. Store the winning name in a generic result holder and join both workers before reporting.

**Acceptance check** — With one ticket and two workers, either name may win. Exactly one booking must succeed and inventory must end at zero.

### One last experiment

Choose one of this chapter's examples. Change its input or initial value, predict the new result, and verify by running it.

[← Previous](../17-threads/README.md) · [All chapters](../../README.md) · [Next →](../19-collections-lists/README.md)
