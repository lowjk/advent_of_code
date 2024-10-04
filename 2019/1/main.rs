use aoc;
use std::time::Instant;

fn main() {
    let now = Instant::now();

    let lines = aoc::input(2019, 1).expect("No valid input given");
    let mut part_1 = 0;
    let mut part_2 = 0;
    for line in lines {
        let mass: i32 = line.parse().expect("Not a number");

        // Part 1: Only one iteration
        let mut fuel = calculate_fuel(mass);
        part_1 += fuel;
        
        // Part 2: Remaining iterations
        while fuel > 0 {
            part_2 += fuel;
            fuel = calculate_fuel(fuel);
        }
    }

    println!("Part 1: {part_1}");
    println!("Part 2: {part_2}");

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

fn calculate_fuel(fuel: i32) -> i32 {
    fuel / 3 - 2
}
