public class ClassroomSeats {
    public static void main(String[] args) {
        int[][] seats = {
            {1, 2, 3},
            {4, 5, 6}
        };
        for (int row = 0; row < seats.length; row++) {
            for (int col = 0; col < seats[row].length; col++) {
                if (col > 0) System.out.print(" ");
                System.out.print(seats[row][col]);
            }
            System.out.println();
        }
    }
}
