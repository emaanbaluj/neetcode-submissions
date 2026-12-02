class Solution {
    public int lastStoneWeight(int[] stones) {

        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());

        for (int stone : stones){
            pq.offer(stone);
        }

        System.out.println("Initial heap: " + pq);

        while (pq.size() > 1){
            int x = pq.poll();
            int y = pq.poll();

            System.out.println("-------------------");
            System.out.println("x: " + x);
            System.out.println("y: " + y);
            System.out.println("Heap after popping x and y: " + pq);

            if (x == y){
                System.out.println("x == y, so both stones are destroyed");
                continue;
            }

            else {
                pq.offer(Math.abs(y - x));
                System.out.println("y - x pushed back: " + (y - x));
            }

            System.out.println("Heap at end of loop: " + pq);
        }

        System.out.println("Final heap: " + pq);
        return pq.isEmpty() ? 0 : pq.peek();
    }
}