class Solution {
    public int lastStoneWeight(int[] stones) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        for (int w : stones) heap.add(w);
        while (heap.size() > 1) {
            int y = heap.poll(), x = heap.poll();
            if (y > x) heap.add(y - x);
        }
        return heap.isEmpty() ? 0 : heap.peek();
    }
}
