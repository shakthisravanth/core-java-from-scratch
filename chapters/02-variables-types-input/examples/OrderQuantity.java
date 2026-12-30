import java.util.Scanner;

public class OrderQuantity {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int quantity = sc.nextInt();
        int price = 25;
        System.out.println("Total: " + (quantity * price));
        sc.close();
    }
}
