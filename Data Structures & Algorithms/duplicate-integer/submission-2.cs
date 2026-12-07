public class Solution {
    public bool hasDuplicate(int[] nums) {
        List<int> seen = new();

        for (int i = 0; i < nums.Length; i++)
        {
            if (seen.Contains(nums[i]))
            {
                return true;
            }
            
            seen.Add(nums[i]);
        }
        return false;
    }
}