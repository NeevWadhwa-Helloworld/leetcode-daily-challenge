use std::collections::HashMap;

struct Cashier {
    prices: HashMap<i32, i32>,
    n: i32,
    discount: i32,
    count: i32,
}

/** 
 * `&self` means the method takes an immutable reference.
 * If you need a mutable reference, change it to `&mut self` instead.
 */
impl Cashier {
    fn new(n: i32, discount: i32, products: Vec<i32>, prices: Vec<i32>) -> Self {
        let mut map = HashMap::new();
        for i in 0..products.len() {
            map.insert(products[i], prices[i]);
        }

        Self {
            prices: map,
            n,
            discount,
            count: 0,
        }
    }

    fn get_bill(&mut self, product: Vec<i32>, amount: Vec<i32>) -> f64 {
        self.count += 1;
        let mut total = 0;

        for i in 0..product.len() {
            total += self.prices[&product[i]] * amount[i];
        }

        let mut bill = total as f64;
        if self.count % self.n == 0 {
            bill *= (100 - self.discount) as f64 / 100.0;
        }

        bill
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * let obj = Cashier::new(n, discount, products, prices);
 * let ret_1: f64 = obj.get_bill(product, amount);
 */
