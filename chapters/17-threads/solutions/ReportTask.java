public class ReportTask {
    public static void main(String[] args) throws InterruptedException {
        Runnable report = new Runnable() {
            public void run() {
                System.out.println("Report generated");
            }
        };
        Thread worker = new Thread(report);
        worker.start();
        worker.join();
        System.out.println("Report sent");
    }
}
