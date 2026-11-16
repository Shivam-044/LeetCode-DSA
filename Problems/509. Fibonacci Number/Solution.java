class Solution {
    public int fib(int n) {
        int a = 0;
        int b = 1;

        if(n<=1){
            return n;
        }

        for(int i = 1; i < n; i++){
            int nxt = a + b;
            a = b;
            b = nxt;
        }
        return b;
    }
}