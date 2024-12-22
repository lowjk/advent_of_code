use std::time::Instant;
use std::collections::{HashMap, HashSet};

fn main() {
    let now = Instant::now();
    
    let secrets = aoc::input(2024, 22)
        .expect("No valid input given")
        .map(|x| x.parse::<i32>().unwrap())
        .collect::<Vec<_>>();
    
    let mut secret_sum = 0;
    let mut all_change_seq = HashMap::new();
    for secret in secrets {
        let mut visited = HashSet::new();
        let mut previous_price = secret % 10;
        let mut price_changes = [0i32; 4];
        for (i, next_secret) in evolve(secret, 2000).iter().enumerate() {
            let j = i % 4;
            let current_price = next_secret % 10;
            price_changes[j] = current_price - previous_price;
            if i >= 3 {
                let changes = [price_changes[if j >= 3 { j - 3 } else { j + 1 }],
                               price_changes[if j >= 2 { j - 2 } else { j + 2 }],
                               price_changes[if j >= 1 { j - 1 } else { j + 3 }],
                               price_changes[j]                                 ];
                if !visited.contains(&changes) {
                    *all_change_seq.entry(changes).or_insert(0) += current_price;
                    visited.insert(changes);
                }
            }
            previous_price = current_price;
        }
        secret_sum += secret as i64;
    }
        
    println!("Part 1: {}", secret_sum);
    println!("Part 2: {}", all_change_seq.values().max().unwrap());

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

fn evolve(mut secret: i32, n: i32) -> Vec<i32> {
    let mut secrets = vec![];
    for _ in 0..n {
        secret = (secret ^ (secret <<  6)) & 0xffffff;
        secret = (secret ^ (secret >>  5)) & 0xffffff;
        secret = (secret ^ (secret << 11)) & 0xffffff;
        secrets.push(secret);
    }
    secrets
}
