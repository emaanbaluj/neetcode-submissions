

class KthLargest {

    private PriorityQueue<Integer> pq;
    private final int k;

    public KthLargest(int k, int[] nums) {
        this.pq = new PriorityQueue<>();
        this.k = k;

        // Store top k elements in heap, if size of heap greater than k, then we poll the minimum values.
        // Iterate over nums
        for (int num : nums) {
            // Put num in heap
            pq.offer(num);

            // If size of heap greater than k, we need to poll the minimum values
            if (pq.size() > k) {
                pq.poll();
            }
        }
    }



    // Add to the heap
    public int add(int val) {
        pq.offer(val);
        // If size of heap greater than k, we need to poll the minimum values
        if (pq.size() > k) {
            pq.poll();
        }
        // Return minimum value of heap
        return pq.peek();
    }
}