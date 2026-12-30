# Core Java quick reference

Use this page after you have worked through the course, when you need to remember a concept quickly.

## Beginner syntax

| Requirement | Java expression or construct |
| :--- | :--- |
| Whole number | int quantity = 3; |
| Decimal | double rate = 7.5; |
| Text | String name = "Anu"; |
| Yes/no | boolean paid = true; |
| Array | int[] values = {10, 20, 30}; |
| Array length | values.length |
| String length | name.length() |
| List length | list.size() |
| Content comparison | name.equals("Anu") |
| Repeat known count | for (int i = 0; i < 5; i++) |
| Repeat while true | while (condition) |
| Read each array/list value | for (String item : names) |

## OOP relationships

| Concept | The idea |
| :--- | :--- |
| Class | Defines a type |
| Object | An instance of a class |
| Constructor | Initialises an object |
| this | The current object |
| static | Member belongs to the class |
| Encapsulation | Protect internal state through useful operations |
| Inheritance | Is-a relationship |
| Overloading | Same method name with different parameter lists |
| Overriding | Subclass implementation of inherited instance method |
| Abstract class | Shared base with optional incomplete operations |
| Interface | Contract or capability |
| final | Prevent reassignment, overriding or subclassing depending on use |
| toString | Textual representation of an object |

## Choosing collections

| Problem | Start with | Why |
| :--- | :--- | :--- |
| Students in arrival order, duplicates allowed | ArrayList | Indexed, ordered, growable |
| Track unique student IDs | HashSet | Membership and uniqueness |
| Remove duplicates, preserve first appearance | LinkedHashSet | Insertion order |
| Sorted unique values | TreeSet | Natural or comparator order |
| Print jobs in arrival order | ArrayDeque as Queue | FIFO |
| Undo the latest operation | ArrayDeque as Deque | LIFO |
| Next highest priority job | PriorityQueue | Retrieval according to ordering |
| Roll number to student | HashMap | Key-value lookup |
| Preserve insertion order of keys | LinkedHashMap | Predictable traversal |
| Sort keys | TreeMap | Ordered keys |

## Method reminders

| Type | Frequently used methods |
| :--- | :--- |
| List | add, get, set, remove, size, contains |
| Set | add, remove, contains, size |
| Queue | offer, peek, poll |
| Deque as stack | push, pop, peek |
| Map | put, get, getOrDefault, containsKey, remove, entrySet |
| Iterator | hasNext, next, remove (when supported) |
| Collections | sort, reverse, reverseOrder |

## Check whether you truly understand

1. Explain what happens between writing a .java file and running a program.
2. Trace a nested loop using a 2-by-2 table.
3. Explain why == is not the right general comparison for String contents.
4. Explain the difference between an object and a reference to it.
5. Show how a private field and a public method enforce a rule.
6. Predict which overridden method executes when a parent reference points to a child object.
7. Explain why a class can implement multiple interfaces.
8. Tell the difference between checked and unchecked exceptions.
9. Describe the difference between start() and run() for a Thread.
10. Choose a suitable collection for a real requirement and justify your choice.

If you cannot explain an answer yet, return to that chapter, run its examples and change something. Understanding is more useful than memorising an answer.

[← Course index](README.md)
