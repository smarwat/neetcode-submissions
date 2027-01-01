class Solution {
    public int maxArea(int[] heights) { 
        int area = 0;
        int currentArea = 0;
        for(int i = 0; i < heights.length; i++){
            for(int j = 1; j < heights.length; j++){
                currentArea = Math.min(heights[i], heights[j]) * Math.abs(j - i);
                if(currentArea >= area){
                    area = currentArea;
                }
            } 
        }    
        return area;        
    }
}
