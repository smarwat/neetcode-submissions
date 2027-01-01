class Solution {
    public int[] twoSum(int[] nums, int target) {
        int numOne;
        int indexOne = 0;
        int indexTwo = 0;
            for(int i = 0; i < nums.length; i++){
                for(int j = 0; j < nums.length; j++){  
                    if(nums[i] + nums[j] == target && i != j){
                        indexOne = j;
                        indexTwo = i;
                    }
                }
            }
            int[] num = {indexOne, indexTwo};
        
        return num;

    }
}
