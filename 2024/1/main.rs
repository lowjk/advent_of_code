use aoc;
use std::time::Instant;
use std::collections::HashMap;

fn main() {
    let now = Instant::now();

    let lines = aoc::input(2024, 1).expect("No valid input given");
    let mut left_list = vec![];
    let mut right_list = vec![];
    let mut left_count = HashMap::new();
    let mut right_count = HashMap::new();
    for line in lines {
        let mut nums = line.split_whitespace();
        let a = nums.next().unwrap().parse::<i32>().unwrap();
        let b = nums.next().unwrap().parse::<i32>().unwrap();
        left_list.push(a);
        right_list.push(b);
        *left_count.entry(a).or_insert(0) += 1;
        *right_count.entry(b).or_insert(0) += 1;
    }

    left_list.sort();
    right_list.sort();
    
    let mut part_1 = 0;
    for i in 0..left_list.len() {
        part_1 += (left_list[i] - right_list[i]).abs();
    }

    println!("Part 1: {part_1}");

    let mut part_2 = 0;
    for &num in left_count.keys() {
        part_2 += num * left_count[&num] * (*right_count.entry(num).or_insert(0));
    }

    println!("Part 2: {part_2}");

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}
