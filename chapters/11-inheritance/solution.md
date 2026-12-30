# Worked solution — Inheritance and super

[← Practice](practice.md) · [← Chapter](README.md)

Create Person with a name and introduce method. Create Employee extending Person and adding a work method. Demonstrate both for Nila.

**Source:** [EmployeeDemo.java](solutions/EmployeeDemo.java)

#### EmployeeDemo.java

```java
class PersonInfo {
    String name;

    PersonInfo(String name) {
        this.name = name;
    }

    void introduce() {
        System.out.println("Name: " + name);
    }
}

class Employee extends PersonInfo {
    Employee(String name) {
        super(name);
    }

    void work() {
        System.out.println("Working");
    }
}

public class EmployeeDemo {
    public static void main(String[] args) {
        Employee e = new Employee("Nila");
        e.introduce();
        e.work();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/EmployeeDemo.java
java -cp out EmployeeDemo
```

**Output:**

```text
Name: Nila
Working
```

Employee is a PersonInfo, so introduce is inherited; work belongs to Employee.

Now return to the challenge and try it independently.
