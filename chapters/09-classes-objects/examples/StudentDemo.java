class Student {
    String name;
    int rollNo;

    Student(String name, int rollNo) {
        this.name = name;
        this.rollNo = rollNo;
    }

    void introduce() {
        System.out.println(rollNo + ": " + name);
    }
}

public class StudentDemo {
    public static void main(String[] args) {
        Student s1 = new Student("Anu", 101);
        Student s2 = new Student("Ravi", 102);
        s1.introduce();
        s2.introduce();
    }
}
