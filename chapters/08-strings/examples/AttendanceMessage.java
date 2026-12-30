public class AttendanceMessage {
    public static void main(String[] args) {
        String[] names = {"Anu", "Ravi", "Meera"};
        StringBuilder message = new StringBuilder("Present: ");
        for (int i = 0; i < names.length; i++) {
            if (i > 0) message.append(", ");
            message.append(names[i]);
        }
        System.out.println(message.toString());
    }
}
