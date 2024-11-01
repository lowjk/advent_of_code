use aoc::{self, intcode};
use std::time::Instant;
use std::collections::VecDeque;

fn main() {
    let now = Instant::now();
    
    let line = aoc::input(2019, 5)
        .expect("No valid input given")
        .next()
        .expect("Input is empty");
    let intcode_program: Vec<_> = line
        .trim()
        .split(',')
        .map( |x| x.parse::<i32>().unwrap() )
        .collect();

    // If turned on, run() function logs output of each diagnostic test and the instruction pointers of the instructions that the test ran
    // This can be viewed by calling dbg!() on the return value of run()
    // If turned off, only outputs the final diagnostic code before the halt
    let logging = false;

    let output = intcode::run(&mut intcode_program.clone(), &VecDeque::from([1]), logging);
    let diagnostic_code = output.last().unwrap().output.unwrap();
    println!("Part 1: {diagnostic_code}");
    
    let output = intcode::run(&mut intcode_program.clone(), &VecDeque::from([5]), logging);
    let diagnostic_code = output.last().unwrap().output.unwrap();
    println!("Part 2: {diagnostic_code}");
    
    let total_time = now.elapsed();
    println!("Total time: {}µs", total_time.as_micros());
}
