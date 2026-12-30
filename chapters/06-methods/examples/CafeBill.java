public class CafeBill {
    static int calculateTotal(int price, int quantity) {
        return price * quantity;
    }

    static void printBill(int total) {
        System.out.println("Total: " + total);
    }

    public static void main(String[] args) {
        int amount = calculateTotal(25, 4);
        printBill(amount);
    }
}
