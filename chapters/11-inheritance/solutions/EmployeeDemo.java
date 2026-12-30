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
