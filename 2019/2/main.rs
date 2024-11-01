use aoc::{self, intcode};
use std::time::Instant;
use std::collections::VecDeque;

fn main() {
    let now = Instant::now();

    let line = aoc::input(2019, 2)
        .expect("No valid input given")
        .next()
        .expect("Input is empty");
    let intcode_program: Vec<_> = line
        .trim()
        .split(',')
        .map( |x| x.parse::<i32>().unwrap() )
        .collect();
    let mut modified_program = intcode_program.clone();
    modified_program[1] = 12;
    modified_program[2] = 2;
    intcode::run(&mut modified_program, &VecDeque::from([]), false);
    println!("Part 1: {}", modified_program[0]);

    'try_pairs: for noun in 0_i32..100 {
        for verb in 0_i32..100 {
            let mut modified_program = intcode_program.clone();
            modified_program[1] = noun;
            modified_program[2] = verb;
            intcode::run(&mut modified_program, &VecDeque::from([]), false);

            let output = modified_program[0];
            if output == 19690720 {
                println!("Part 2: {}", 100 * noun + verb);
                break 'try_pairs;
            }
        }
    }

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}
