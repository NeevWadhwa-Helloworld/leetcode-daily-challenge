impl Solution {
    pub fn minimum_total(triangle: Vec<Vec<i32>>) -> i32 {
        let mut rows = triangle.into_iter().rev();
        let mut dp = rows.next().unwrap();
        for row in rows {
            for i in 0..row.len() {
                dp[i] = row[i] + dp[i].min(dp[i + 1]);
            }
        }
        dp[0]
    }
}
