use aoc;
use std::time::Instant;
use std::collections::HashMap;

fn main() {
    let now = Instant::now();

    let mut lines = aoc::input(2024, 19).expect("No valid input given");

    let binding = lines.next().unwrap();
    let patterns = binding.split(", ").collect::<Vec<_>>();
    
    lines.next();
    
    let designs = lines.collect::<Vec<_>>();
    let mut cache: HashMap<&str, i64> = HashMap::new();
    let possible = designs
        .iter()
        .map(|x| valid_designs(&mut cache, &x, &patterns))
        .filter(|&x| x > 0)
        .collect::<Vec<_>>();

    println!("Part 1: {}", possible.iter().count());
    println!("Part 2: {}", possible.iter().sum::<i64>());

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

fn valid_designs<'a>
(   
    cache: &mut HashMap<&'a str, i64>,
    design: &'a str,
    patterns: &[&str]
) -> i64 {
    if let Some(&n) = cache.get(&design) { return n; }
    if design.is_empty() { return 1; }
    let mut n = 0;
    for &pattern in patterns {
        let i = pattern.len();
        if i <= design.len() && *pattern == design[..i] {
            n += valid_designs(cache, &design[i..], &patterns);
        }
    }
    cache.insert(&design, n);
    n
}
