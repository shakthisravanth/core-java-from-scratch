class Notification {
    void send() {
        System.out.println("Sending notification");
    }
}

class EmailNotification extends Notification {
    @Override
    void send() {
        System.out.println("Sending email");
    }
}

class SmsNotification extends Notification {
    @Override
    void send() {
        System.out.println("Sending SMS");
    }
}

public class NotificationDemo {
    public static void main(String[] args) {
        Notification n = new EmailNotification();
        n.send();
        n = new SmsNotification();
        n.send();
    }
}
