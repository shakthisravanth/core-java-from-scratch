# Practice — Static members and encapsulation

[← Chapter](README.md)

## Practice problem

Build a Product with private price. setPrice accepts only values greater than zero. Create a product priced 100, attempt -20, then print the price.

**Expected output**

```text
100
```

Write your own program first. When you are ready, [check the worked solution](solution.md).

## Independent challenge

Design a Student class with private marks and reject marks outside 0 to 100. Use a static count of successful registrations. Validate marks before the constructor increments that count.

### Check your work

Start a fresh run. Attempt each registration in order and check the count even after a rejection.

| Marks | Accepted? | Count after the attempt |
| --- | --- | --- |
| -1 | No | 0 |
| 0 | Yes | 1 |
| 100 | Yes | 2 |
| 101 | No | 2 |

Write down your prediction, run the program and explain the first place where the result differs.

## Mini project · Student records

Create two students with private marks and a shared count of successful registrations. Validate marks before incrementing the count.

**Acceptance check** — Update one student and verify that the other stays unchanged. Reject 101 without increasing the count.

### One last experiment

Choose one of this chapter's examples. Change its input or initial value, predict the new result, and verify by running it.

[← Previous](../09-classes-objects/README.md) · [All chapters](../../README.md) · [Next →](../11-inheritance/README.md)
