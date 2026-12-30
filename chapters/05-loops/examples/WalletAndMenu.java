import java.util.Scanner;

public class WalletAndMenu {
    public static void main(String[] args) {
        int balance = 30;
        while (balance >= 10) {
            balance -= 10;
            System.out.println("Remaining: " + balance);
        }
        Scanner sc = new Scanner(System.in);
        int choice;
        do {
            System.out.println("Menu shown");
            System.out.println("Enter choice (0 to exit):");
            if (!sc.hasNextInt()) {
                System.out.println("Please enter a whole number.");
                break;
            }
            choice = sc.nextInt();
        } while (choice != 0);
        sc.close();
        for (int n = 1; n <= 5; n++) {
            if (n == 2) continue;
            if (n == 4) break;
            System.out.println(n);
        }
    }
}
