class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {
        unordered_map<int,int> seen;
        int size=nums.size();
        for (int i=0; i<size; i++) {
            int val=nums[i];
            if (seen.find(val)!=seen.end() && i-seen[val]<=k) {
                return true;
            }
            seen[val] = i;
        }
        return false;        
    }
};
