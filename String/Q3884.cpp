class Solution {
public:
    int firstMatchingIndex(string s) {
        int size=s.size();
        for(int i=0;i<=size/2;i++){
            if(s[i]==s[size-1-i]){
                return i;
            }
        }
        return -1;
    }
};
