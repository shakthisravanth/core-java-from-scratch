# 17. Multithreading fundamentals

[← Previous](../16-file-handling/README.md) · [All chapters](../../README.md) · [Next →](../18-wrappers-generics/README.md)

**Your goal** — Explain how two workers can lose an update and how to prevent it.

## The problem

Imagine a video application playing a video while downloading the next part and responding to a pause button. These activities can make progress concurrently. A thread is a path of execution inside a process.

### Process, thread and concurrency

A process is a running program, with its own resources. Threads within a process share many resources but have their own execution stacks. Concurrency means activities overlap in progress; parallelism means activities execute at the same instant. A single CPU core may interleave threads; multiple cores can run work in parallel.

Every Java application begins with a main thread. Use Thread.start() to request a new thread of execution. Calling run() directly is just a regular method call on the current thread. A Runnable represents a task that a thread can run.

join() waits for a worker to finish. It can throw InterruptedException. An interrupt is a cooperative signal, not a safe forced termination command.

### Shared data

count++ is a read-modify-write operation, not one indivisible action. If two threads update the same counter, their steps can overlap. synchronized can protect a critical section when all competing operations coordinate on the same monitor.

Thread execution order is not automatically predictable. We use join in the examples to make the observed output reliable.

---

## Why can two increments produce only one change?

Suppose count starts at 7. Worker A reads 7, then worker B also reads 7. Both calculate 8 and both write 8. Two increments should have produced 9. This sequence is one possible schedule, so a successful run alone cannot prove safety.

A synchronized instance method acquires the receiver’s monitor before executing. Both workers must use the same counter for this protection to work. The second worker waits while the first reads and updates the count. Joining the workers makes main wait for completion. Waiting alone cannot repair a lost update.

A worker may be runnable, blocked waiting for a monitor or waiting for another thread. A timed sleep pauses the current thread and keeps any held monitor. Two workers that each hold a lock the other needs can deadlock. Acquire multiple locks in a consistent order.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/17-threads`, use the shorter commands under **Run it**.

### Example 1: BackgroundTask

[BackgroundTask.java](examples/BackgroundTask.java)

```java
class DownloadTask implements Runnable {
    @Override
    public void run() {
        System.out.println("Download completed");
    }
}

public class BackgroundTask {
    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(new DownloadTask());
        worker.start();
        worker.join();
        System.out.println("Main continues");
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which message must come after join?

[**Play BackgroundTask.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#BackgroundTask)

<details>
<summary>Watch the repeating diagram</summary>

![main starts worker, joins it, and prints Main continues only after the worker has completed.](../../assets/diagrams/17-threads.svg)

main starts worker, joins it, and prints Main continues only after the worker has completed.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create the worker Thread object; it has not started executing run yet.
2. start makes the worker eligible to run on a separate execution path.
3. In this illustrated schedule, main waits in join while the worker runs.
4. The worker executes run and prints Download completed.
5. The worker finishes. join returns and main can continue.
6. main prints its message after the worker output.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/BackgroundTask.java
java -cp out BackgroundTask
```

**Output:**

```text
Download completed
Main continues
```

start launches the worker. join ensures the download message is printed before main continues.

### Example 2: SharedCounter

[SharedCounter.java](examples/SharedCounter.java)

```java
class Counter {
    private int count;
    synchronized void increment() {
        count++;
    }
    synchronized int getCount() {
        return count;
    }
}
public class SharedCounter {
    public static void main(String[] args) throws InterruptedException {
        Counter counter = new Counter();
        Runnable task = () -> {
            for (int i = 0; i < 1000; i++) counter.increment();
        };
        Thread t1 = new Thread(task);
        Thread t2 = new Thread(task);
        t1.start();
        t2.start();
        t1.join();
        t2.join();
        System.out.println(counter.getCount());
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** What count do you expect after both workers finish?

[**Play SharedCounter.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#SharedCounter)

<details>
<summary>Watch the repeating diagram</summary>

![The synchronized method admits one thread at a time. Both threads finish their 1000 increments; join precedes the final count of 2000.](../../assets/diagrams/17-threads-example-2.svg)

The synchronized method admits one thread at a time. Both threads finish their 1000 increments; join precedes the final count of 2000.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Start t1; t2 is still NEW.
2. Start t2; both threads may now execute.
3. One possible schedule: t1 owns the monitor, so t2 is blocked when it tries to enter.
4. t1 increments the shared count from 0 to 1 while holding the monitor.
5. After t1 exits, t2 acquires the monitor and enters increment.
6. t2 sees the new count and increments it to 2.
7. Skip visual repetition: the remaining 999 increments from each thread are also serialized.
8. main waits until t1 has finished (or returns immediately if already done).
9. main also waits for t2 to finish.
10. Both threads have completed. The synchronized getter returns 2000.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/SharedCounter.java
java -cp out SharedCounter
```

**Output:**

```text
2000
```

Both workers share one Counter. The synchronized method allows one worker at a time to update that object's count. The lambda is a short implementation of Runnable.run; lambdas are covered again in the sorting chapter.

## Debug it

What changes if you call run directly instead of start?

<details>
<summary>Check your reasoning</summary>

The current thread executes run like a normal method call. Start schedules a new thread to execute it.

</details>

### A common mistake

Do not call start twice on the same Thread instance. Calling run directly does not create a new thread. Do not depend on a particular interleaving of two threads unless your program establishes the order.

## Try it and check

Draw one lane per worker and one for the main thread. Mark the two calls to `join()` on the main lane. They guarantee the workers finish before the final print. Mark the synchronized increment on the worker lanes. That lock protects the shared counter. The animation shows one possible ordering. Other schedules can produce the same correct result.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>What is the difference between start and run?</summary>

start begins a new execution thread; run called directly executes on the caller's thread.

</details>

<details>
<summary>Why use join here?</summary>

To wait until the worker completes.

</details>

---

[← Previous](../16-file-handling/README.md) · [All chapters](../../README.md) · [Next →](../18-wrappers-generics/README.md)
