# 17. Multithreading fundamentals

[← Reading and writing text files](../16-file-handling/README.md) · [Course index](../../README.md) · [Wrapper classes and generics →](../18-wrappers-generics/README.md)

## Let's understand it first

Imagine a video application playing a video while downloading the next part and responding to a pause button. These activities can make progress concurrently. A thread is a path of execution inside a process.

<!-- course-visual:start -->
**Predict before watching.** Which message must come after join?

<details>
<summary>Watch BackgroundTask.java step by step</summary>

![main starts worker, joins it, and prints Main continues only after the worker has completed.](../../assets/diagrams/17-threads.svg)

main starts worker, joins it, and prints Main continues only after the worker has completed.

</details>

[Open the offline player file](../../docs/index.html#BackgroundTask) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Process, thread and concurrency

A process is a running program, with its own resources. Threads within a process share many resources but have their own execution stacks. Concurrency means activities overlap in progress; parallelism means activities execute at the same instant. A single CPU core may interleave threads; multiple cores can run work in parallel.

Every Java application begins with a main thread. Use Thread.start() to request a new thread of execution. Calling run() directly is just a regular method call on the current thread. A Runnable represents a task that a thread can run.

join() waits for a worker to finish. It can throw InterruptedException. An interrupt is a cooperative signal, not a safe forced termination command.

### Shared data

count++ is a read-modify-write operation, not one indivisible action. If two threads update the same counter, their steps can overlap. synchronized can protect a critical section when all competing operations coordinate on the same monitor.

Thread execution order is not automatically predictable. We use join in the examples to make the observed output reliable.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: BackgroundTask

**Source:** [BackgroundTask.java](examples/BackgroundTask.java)

#### BackgroundTask.java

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

**Run from this chapter's folder:**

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

**Source:** [SharedCounter.java](examples/SharedCounter.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** What count do you expect after both workers finish?

<details>
<summary>Watch SharedCounter.java step by step</summary>

![The synchronized method admits one thread at a time. Both threads finish their 1000 increments; join precedes the final count of 2000.](../../assets/diagrams/17-threads-example-2.svg)

The synchronized method admits one thread at a time. Both threads finish their 1000 increments; join precedes the final count of 2000.

</details>

[Open the offline player file](../../docs/index.html#SharedCounter) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### SharedCounter.java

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

**Run from this chapter's folder:**

```bash
javac -d out examples/SharedCounter.java
java -cp out SharedCounter
```

**Output:**

```text
2000
```

Both workers share one Counter. The synchronized method allows one worker at a time to update that object's count. The lambda is a short implementation of Runnable.run; lambdas are covered again in the sorting chapter.

## A common mistake

Do not call start twice on the same Thread instance. Calling run directly does not create a new thread. Do not depend on a particular interleaving of two threads unless your program establishes the order.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Reading and writing text files](../16-file-handling/README.md) · [Course index](../../README.md) · [Wrapper classes and generics →](../18-wrappers-generics/README.md)
