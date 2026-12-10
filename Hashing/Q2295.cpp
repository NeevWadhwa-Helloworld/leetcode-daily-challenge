class Solution {
public:
    vector<int> arrayChange(vector<int>& nums,vector<vector<int>>& operations) {
        int n=nums.size();
        unordered_map<int,int> p;
        for (int i=1;i<n;i++) {
            p[nums[i]]=i;
        }
        for (const auto& l : operations) {
            int x=l[0];
            int y=l[1];
            int i=p[x];
            nums[i]=y;
            p[y]=i;
        }
        return nums;
    }
};
