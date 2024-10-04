use aoc;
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

    let output = run(&intcode_program, &VecDeque::from([1]), logging);
    let diagnostic_code = output.last().unwrap().output.unwrap();
    println!("Part 1: {diagnostic_code}");
    
    let output = run(&intcode_program, &VecDeque::from([5]), logging);
    let diagnostic_code = output.last().unwrap().output.unwrap();
    println!("Part 2: {diagnostic_code}");
    
    let total_time = now.elapsed();
    println!("Total time: {}µs", total_time.as_micros());
}

#[derive(PartialEq, Debug)]
enum ParameterMode {
    Position,
    Immediate,
}

#[derive(Debug)]
struct Instruction {
    opcode: u8,
    modes: [ParameterMode; 3],
}

impl Instruction {
    fn from(num: i32) -> Self {
        let opcode = (num % 100) as u8;
        if !((opcode >= 1 && opcode <= 8) || opcode == 99) {
            panic!("Invalid opcode: {opcode}");
        }
        let param_1 = (num % 1000) / 100;
        let param_2 = (num % 10000) / 1000;
        let param_3 = (num % 100000) / 10000;
        let modes: [ParameterMode; 3] = [param_1, param_2, param_3]
            .iter()
            .map( |x| match x {
                0 => ParameterMode::Position,
                1 => ParameterMode::Immediate,
                _ => panic!("Invalid parameter mode: {x}"),
            })
            .collect::<Vec<ParameterMode>>()
            .try_into()
            .unwrap();
        Self { opcode, modes }
    }

    fn jmp_val(&self) -> Result<i32, String> {
        match self.opcode {
            1 => Ok(4),
            2 => Ok(4),
            3 => Ok(2),
            4 => Ok(2),
            7 => Ok(4),
            8 => Ok(4),
            _ => Err(format!("Invalid opcode: {}", self.opcode)),
        }
    }
}

#[derive(Debug, Clone)]
struct DiagnosticTest {
    output: Option<i32>,
    instr_ptrs: Vec<usize>,
}

impl DiagnosticTest {
    fn new() -> Self {
        Self { 
            output: None,
            instr_ptrs: Vec::<usize>::new(),
        }
    }

    fn clear(&mut self) {
        self.output = None;
        self.instr_ptrs.clear();
    }

    #[allow(dead_code)]
    fn is_empty(&self) -> bool {
        self.output == None && self.instr_ptrs.len() == 0
    }

    fn add_output(&mut self, output: i32) {
        self.output = Some(output);
    }
}

// TODO: Expected number of inputs is one, so replace VecDeque with integer and add checker to ensure
// the input isn't used more than once, i.e. there is only one instruction with opcode 3
fn run(intcode_program: &[i32], inputs: &VecDeque<i32>, logging: bool) -> Vec<DiagnosticTest> {
    // Copy program and inputs so as to not modify original
    let mut prog = intcode_program.to_vec();
    let mut inputs = inputs.clone();

    // Instruction pointer will be managed in this function
    let mut instr_ptr = 0;

    let mut diagnostic_code = 0;
    let mut test = DiagnosticTest::new();
    let mut testlist = Vec::<DiagnosticTest>::new();

    loop {
        let instr = Instruction::from(prog[instr_ptr]);
        
        if instr.opcode == 99 {
            if logging {
                return testlist;
            } else {
                test.add_output(diagnostic_code);
                testlist.push(test);
                return testlist;
            }
        }

        let output = match instr.opcode {
            1 => do_add  (instr_ptr, &mut prog, &instr),
            2 => do_mult (instr_ptr, &mut prog, &instr),
            3 => do_write(instr_ptr, &mut prog, &instr, inputs.pop_front().expect("Not enough input values")),
            4 => do_read (instr_ptr, &mut prog, &instr),
            5 => do_jmp  (instr_ptr, &prog, &instr, true),
            6 => do_jmp  (instr_ptr, &prog, &instr, false),
            7 => do_lt   (instr_ptr, &mut prog, &instr),
            8 => do_eq   (instr_ptr, &mut prog, &instr),
            _ => panic!("Invalid opcode: {}", instr.opcode),
        };

        if logging {
            if instr.opcode == 4 {
                test.add_output(output);
                testlist.push(test.clone());
                test.clear();
            } else {
                test.instr_ptrs.push(instr_ptr);
            }
        } else {
            if instr.opcode == 4 {
                diagnostic_code = output;
            }
        }

        if instr.opcode == 5 || instr.opcode == 6 {
            instr_ptr = output as usize;
        } else {
            instr_ptr += match instr.jmp_val() {
                Ok(val) => val as usize,
                Err(msg) => panic!("{msg}"),
            };
        }
    }
}

fn do_add(instr_ptr: usize, prog: &mut Vec<i32>, instr: &Instruction) -> i32 {
    let op1 = match instr.modes[0] {
        ParameterMode::Position => prog[prog[instr_ptr + 1] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 1],
    };
    let op2 = match instr.modes[1] {
        ParameterMode::Position => prog[prog[instr_ptr + 2] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 2],
    };
    let dst_addr = match instr.modes[2] {
        ParameterMode::Position => prog[instr_ptr + 3] as usize,
        ParameterMode::Immediate => panic!("Parameter cannot be written to in immediate mode")
    };
    prog[dst_addr] = op1 + op2;
    0
}

fn do_mult(instr_ptr: usize, prog: &mut Vec<i32>, instr: &Instruction) -> i32 {
    let op1 = match instr.modes[0] {
        ParameterMode::Position => prog[prog[instr_ptr + 1] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 1],
    };
    let op2 = match instr.modes[1] {
        ParameterMode::Position => prog[prog[instr_ptr + 2] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 2],
    };
    let dst_addr = match instr.modes[2] {
        ParameterMode::Position => prog[instr_ptr + 3] as usize,
        ParameterMode::Immediate => panic!("Parameter cannot be written to in immediate mode")
    };
    prog[dst_addr] = op1 * op2;
    0
}

fn do_write(instr_ptr: usize, prog: &mut Vec<i32>, instr: &Instruction, input: i32) -> i32 {
    let dst = match instr.modes[0] {
        ParameterMode::Position => prog[instr_ptr + 1] as usize,
        ParameterMode::Immediate => panic!("Parameter cannot be written to in immediate mode"),
    };
    prog[dst] = input;
    0
}

fn do_read(instr_ptr: usize, prog: &mut Vec<i32>, instr: &Instruction) -> i32 {
    match instr.modes[0] {
        ParameterMode::Position => prog[prog[instr_ptr + 1] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 1],
    }
}

fn do_jmp(instr_ptr: usize, prog: &Vec<i32>, instr: &Instruction, if_true: bool) -> i32 {
    let op1 = match instr.modes[0] {
        ParameterMode::Position => prog[prog[instr_ptr + 1] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 1],
    };
    let op2 = match instr.modes[1] {
        ParameterMode::Position => prog[prog[instr_ptr + 2] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 2],
    };
    if (op1 != 0) == if_true {
        op2
    } else {
        (instr_ptr + 3) as i32
    }
}

fn do_lt(instr_ptr: usize, prog: &mut Vec<i32>, instr: &Instruction) -> i32 {
    let op1 = match instr.modes[0] {
        ParameterMode::Position => prog[prog[instr_ptr + 1] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 1],
    };
    let op2 = match instr.modes[1] {
        ParameterMode::Position => prog[prog[instr_ptr + 2] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 2],
    };
    let dst_addr = match instr.modes[2] {
        ParameterMode::Position => prog[instr_ptr + 3] as usize,
        ParameterMode::Immediate => panic!("Parameter cannot be written to in immediate mode")
    };
    prog[dst_addr] = if op1 < op2 { 1 } else { 0 };
    0
}

fn do_eq(instr_ptr: usize, prog: &mut Vec<i32>, instr: &Instruction) -> i32 {
    let op1 = match instr.modes[0] {
        ParameterMode::Position => prog[prog[instr_ptr + 1] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 1],
    };
    let op2 = match instr.modes[1] {
        ParameterMode::Position => prog[prog[instr_ptr + 2] as usize],
        ParameterMode::Immediate => prog[instr_ptr + 2],
    };
    let dst_addr = match instr.modes[2] {
        ParameterMode::Position => prog[instr_ptr + 3] as usize,
        ParameterMode::Immediate => panic!("Parameter cannot be written to in immediate mode")
    };
    prog[dst_addr] = if op1 == op2 { 1 } else { 0 };
    0
}
