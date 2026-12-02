
class Solution {

    public int squaredSum(int[] point) {
        return point[0] * point[0] + point[1] * point[1];
    }

    public int[][] kClosest(int[][] points, int k) {
        PriorityQueue<int[]> pq = new PriorityQueue<>(
            (x, y) -> Integer.compare(squaredSum(x), squaredSum(y))
        );

        for (int[] point : points) {
            pq.offer(point);
        }

        for (int[] point : pq) {
            System.out.println(Arrays.toString(point));
        }


        int[][] res = new int[k][2];

        int i = 0;

        while (k > 0) {
            res[i] = pq.poll();
            i++;
            k--;
        }

        return res;
    }
}