class Solution {

    public String encode(List<String> strs) {
        StringBuilder sb = new StringBuilder();
        for(String s : strs){
            sb.append(s.length()).append("#").append(s);
        }

        return sb.toString();

    }
    public List<String> decode(String str) {
        List<String> res = new ArrayList<>();
        int i = 0;
        
        while (i < str.length()) {
            // 1. Find the delimiter '#' to get the length
            int j = i;
            while (str.charAt(j) != '#') {
                j++;
            }
            
            // 2. Parse the length
            int length = Integer.parseInt(str.substring(i, j));
            
            // 3. Extract the exact string of that length
            int start = j + 1;
            int end = start + length;
            res.add(str.substring(start, end));
            
            // 4. Move pointer i to the start of the next encoded chunk
            i = end;
        }
        
        return res;
    }

}
