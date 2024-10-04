use aoc;
use std::time::Instant;

fn main() {
    let now = Instant::now();

    let line = aoc::input(2019, 2)
        .expect("No valid input given")
        .next()
        .expect("Input is empty");
    let intcode_program: Vec<_> = line
        .trim()
        .split(',')
        .map( |x| x.parse::<usize>().unwrap() )
        .collect();
    println!("Part 1: {}", (run(&intcode_program, 12, 2)));

    'try_pairs: for noun in 0..100 {
        for verb in 0..100 {
            let output = run(&intcode_program, noun, verb);
            if output == 19690720 {
                println!("Part 2: {}", 100 * noun + verb);
                break 'try_pairs;
            }
        }
    }

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

fn run(intcode_program: &[usize], noun: usize, verb: usize) -> usize {
    // Replace program values with inputs
    let mut prog = intcode_program.to_vec();
    prog[1] = noun;
    prog[2] = verb;

    let mut instr_ptr = 0;
    loop {
        let opcode = prog[instr_ptr];

        // Opcode 99 encountered. Halt program
        if opcode == 99 { break prog[0] };
        
        let src1 = prog[instr_ptr + 1];
        let src2 = prog[instr_ptr + 2];
        let dest = prog[instr_ptr + 3];
        let result = match opcode {
            1 => prog[src1] + prog[src2],
            2 => prog[src1] * prog[src2],
            _ => panic!("Invalid opcode found at address {}", instr_ptr),
        };
        prog[dest] = result;

        instr_ptr += 4;
    }
}
