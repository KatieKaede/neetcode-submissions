class Solution {
    public int maxArea(int[] heights) {
        int left = 0;
        int right = heights.length - 1;
        int max_area = 0;

        while (left < right) {
            max_area = Math.max(max_area, Math.min(heights[left], heights[right]) * (right - left));

            if (heights[left] < heights[right]) {
                left += 1;
            } else {
                right -= 1;
            }
        }
        return max_area;
    }
}
