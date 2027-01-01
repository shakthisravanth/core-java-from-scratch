# Practice — Mini project: Student Registry

[← Chapter](README.md)

## Practice problem

Build a simple library issue queue. Keep pending book names in a Queue, and processed unique books in a Set. Process all jobs in order; report the number of distinct book titles.

**Expected output**

```text
Issued: Java
Issued: DSA
Issued: Java
Distinct titles: 2
```

Write your own program first. When you are ready, [check the worked solution](solution.md).

## Independent challenge

Extend StudentRegistry into a console application with five choices: register, search, mark present, view ranked students and exit. Add invalid-input handling and a clear message for unknown IDs. Do it one feature at a time.

### Build in stages

1. Register one learner and reject a repeat of the same roll number.
2. Search for an existing and a missing roll number.
3. Add attendance and check that repeated marks do not increase its size.
4. Rank by descending marks, then by increasing roll number for ties.
5. Put the four operations behind a menu and add a fifth choice to exit.

An invalid choice should print a message and show the menu again. A search for 999 should report a missing ID without adding a learner.

### Check your work

Register 101 twice, mark it twice, then try unknown 999. Expect one registration and one attendance record.

Write down your prediction, run the program and explain the first place where the result differs.

### One last experiment

Choose one of this chapter's examples. Change its input or initial value, predict the new result, and verify by running it.

[← Previous](../23-iterate-and-sort/README.md) · [All chapters](../../README.md) · [Next →](../../QUICK_REFERENCE.md)
