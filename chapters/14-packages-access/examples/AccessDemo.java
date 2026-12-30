class LocalDetails {
    private String secret = "internal";
    String department = "Training";
    public String getSecret() {
        return secret;
    }
}

public class AccessDemo {
    public static void main(String[] args) {
        LocalDetails d = new LocalDetails();
        System.out.println(d.department);
        System.out.println(d.getSecret());
    }
}
