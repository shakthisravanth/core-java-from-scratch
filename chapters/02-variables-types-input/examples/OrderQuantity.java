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
        int price = 25;
        System.out.println("Total: " + (quantity * price));
        sc.close();
    }
}
