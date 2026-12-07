impl Solution {
    pub fn minimum_buckets(hamsters: String) -> i32 {
        if hamsters == "H"
            || hamsters.starts_with("HH")
            || hamsters.ends_with("HH")
            || hamsters.contains("HHH")
        {
            return -1;
        }
        let total_hamsters = hamsters.matches('H').count();
        let shared_pairs = hamsters.matches("H.H").count();
        (total_hamsters - shared_pairs) as i32
    }
}
