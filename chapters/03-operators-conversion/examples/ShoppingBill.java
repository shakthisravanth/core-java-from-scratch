public class ShoppingBill {
    public static void main(String[] args) {
        int price = 120;
        int quantity = 3;
        int discount = 40;
        int total = price * quantity - discount;
        boolean deliveryFree = total >= 300;
        System.out.println("Bill: " + total);
        System.out.println("Free delivery: " + deliveryFree);
    }
}
