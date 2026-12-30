public class DeliveryCharge {
    public static void main(String[] args) {
        int orderAmount = 480;
        if (orderAmount >= 500) {
            System.out.println("Free delivery");
        } else {
            System.out.println("Delivery charge: 40");
        }
    }
}
