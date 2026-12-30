class DownloadTask implements Runnable {
    @Override
    public void run() {
        System.out.println("Download completed");
    }
}

public class BackgroundTask {
    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(new DownloadTask());
        worker.start();
        worker.join();
        System.out.println("Main continues");
    }
}
