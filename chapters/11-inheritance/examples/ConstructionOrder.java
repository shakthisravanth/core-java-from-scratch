class Person {
    Person() {
        System.out.println("Person constructor");
    }
}

class StudentPerson extends Person {
    StudentPerson() {
        super();
        System.out.println("Student constructor");
    }
}

public class ConstructionOrder {
    public static void main(String[] args) {
        new StudentPerson();
    }
}
