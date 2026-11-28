class Solution {
public:
    vector<vector<int>> adj;
    vector<int> ans, last = vector<int>(26, -1);

    void dfs(int u,const string& s) {
        int c = s[u] - 'a', prev = last[c];
        last[c] = u;
        for (int v:adj[u]) {
            dfs(v, s);
            int p=last[s[v]-'a'];
            ans[p==-1 ? u : p]+=ans[v];
        }
        last[c] = prev;
    }

    vector<int> findSubtreeSizes(vector<int>& parent, string s) {
        int n = parent.size();
        adj.resize(n);
        ans.assign(n, 1);
        for (int i=1;i<n;i++){
            adj[parent[i]].push_back(i);
        }
        dfs(0, s);
        return ans;
    }
};
