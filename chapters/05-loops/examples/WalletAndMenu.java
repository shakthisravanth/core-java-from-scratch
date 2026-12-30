public class WalletAndMenu {
    public static void main(String[] args) {
        int balance = 30;
        while (balance >= 10) {
            balance -= 10;
            System.out.println("Remaining: " + balance);
        }
        int choice = 0;
        do {
            System.out.println("Menu shown once");
        } while (choice != 0);
        for (int n = 1; n <= 5; n++) {
            if (n == 2) continue;
            if (n == 4) break;
            System.out.println(n);
        }
    }
}
