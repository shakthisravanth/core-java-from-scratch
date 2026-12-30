public class StudentId {
    public static void main(String[] args) {
        String name = "  Anu  ";
        String cleaned = name.trim();
        System.out.println(cleaned);
        System.out.println(cleaned.length());
        System.out.println(cleaned.substring(0, 2));
        System.out.println(cleaned.equals("Anu"));
        System.out.println(cleaned.charAt(0));
    }
}
