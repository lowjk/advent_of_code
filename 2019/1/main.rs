use std::io;

fn main() {
    let mut part_1 = 0;
    let mut part_2 = 0;
    for line in io::stdin().lines() {
        let mass: i32 = line.unwrap().parse().expect("Not a number");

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
}

fn calculate_fuel(fuel: i32) -> i32 {
    fuel / 3 - 2
}
