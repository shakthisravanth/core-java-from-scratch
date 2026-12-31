# Practice — Multithreading fundamentals

[← Chapter](README.md)

## Practice problem

Start a worker that prints Report generated. Wait for it to finish and then print Report sent.

**Expected output**

```text
Report generated
Report sent
```

Write your own program first. When you are ready, [check the worked solution](solution.md).

## Independent challenge

Create two workers that increment one shared synchronized counter 100 times each. Wait for both and print the result. Then explain the difference if synchronization is removed.

### Check your work

Two workers × 100 must yield 200 after both joins. Explain why an unsafe run can also happen to print 200.

Write down your prediction, run the program and explain the first place where the result differs.

### One last experiment

Choose one of this chapter's examples. Change its input or initial value, predict the new result, and verify by running it.

[← Reading and writing text files](../16-file-handling/README.md) · [Course index](../../README.md) · [Wrapper classes and generics →](../18-wrappers-generics/README.md)
