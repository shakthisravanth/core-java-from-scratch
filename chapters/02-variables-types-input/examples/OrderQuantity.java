import java.util.Scanner;

public class OrderQuantity {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter quantity: ");
        if (!sc.hasNextInt()) {
            System.out.println("Please enter a whole number.");
            sc.close();
            return;
        }
        int quantity = sc.nextInt();
        if (quantity <= 0) {
            System.out.println("Quantity must be positive.");
            sc.close();
            return;
        }
        int price = 25;
        long total = (long) quantity * price;
        System.out.println("Total: " + total);
        sc.close();
    }
}
