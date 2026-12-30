class Admission {
    static int count = 0;
    String studentName;

    Admission(String studentName) {
        this.studentName = studentName;
        count++;
    }
}

public class AdmissionCounter {
    public static void main(String[] args) {
        Admission a = new Admission("Anu");
        Admission b = new Admission("Ravi");
        System.out.println(a.studentName);
        System.out.println(b.studentName);
        System.out.println("Admissions: " + Admission.count);
    }
}
