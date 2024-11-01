use std::collections::VecDeque;

#[derive(PartialEq, Debug)]
pub enum ParameterMode {
    Position,
    Immediate,
}

#[derive(Debug)]
pub struct Instruction {
    pub opcode: u8,
    pub modes: [ParameterMode; 3],
}

impl Instruction {
    pub fn from(num: i32) -> Self {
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

    pub fn jmp_val(&self) -> Result<i32, String> {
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
pub struct DiagnosticTest {
    pub output: Option<i32>,
    pub instr_ptrs: Vec<usize>,
}

impl DiagnosticTest {
    pub fn new() -> Self {
        Self { 
            output: None,
            instr_ptrs: Vec::<usize>::new(),
        }
    }

    pub fn clear(&mut self) {
        self.output = None;
        self.instr_ptrs.clear();
    }

    #[allow(dead_code)]
    pub fn is_empty(&self) -> bool {
        self.output == None && self.instr_ptrs.len() == 0
    }

    pub fn add_output(&mut self, output: i32) {
        self.output = Some(output);
    }
}

pub fn run(prog: &mut Vec<i32>, inputs: &VecDeque<i32>, logging: bool) -> Vec<DiagnosticTest> {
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
            1 => do_add  (instr_ptr, prog, &instr),
            2 => do_mult (instr_ptr, prog, &instr),
            3 => do_write(instr_ptr, prog, &instr, inputs.pop_front().expect("Not enough input values")),
            4 => do_read (instr_ptr, prog, &instr),
            5 => do_jmp  (instr_ptr, prog, &instr, true),
            6 => do_jmp  (instr_ptr, prog, &instr, false),
            7 => do_lt   (instr_ptr, prog, &instr),
            8 => do_eq   (instr_ptr, prog, &instr),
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