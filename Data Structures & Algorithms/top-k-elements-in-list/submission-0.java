class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        HashMap<Integer, Integer> myHashMap = new HashMap<>();
        Arrays.sort(nums);
        for(int i = 0; i < nums.length; i++){
            int count = 0;
            if(i != 0 && nums[i] == nums[i - 1]){
                continue;
            }
            for(int j = 0; j < nums.length; j++){
                if(nums[i] == nums[j]){
                    count++;
                }
            }
            myHashMap.put(nums[i], count);
        }
        int[] blah = new int[k];
        List<Integer> keys = myHashMap.entrySet().stream().sorted(Map.Entry.<Integer, Integer>comparingByValue().reversed()).limit(k).map(Map.Entry::getKey).collect(Collectors.toList());
        int[] intArray = keys.stream().mapToInt(Integer::intValue).toArray();

        return intArray;
    }
}
