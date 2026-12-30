package training;

public class Course {
    private String name;

    public Course(String name) {
        this.name = name;
    }

    public void display() {
        System.out.println("Course: " + name);
    }
}
