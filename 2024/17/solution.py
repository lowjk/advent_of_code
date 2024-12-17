#!/usr/bin/env python3
# Solution from https://github.com/elklepo/aoc/blob/main/2024/day17/xpl.py
# Comment at https://reddit.com/r/adventofcode/comments/1hg38h/2024_day_17_solutions/m2h4sxf/
#
# Example reverse engineering solution (only works with specific input)
# https://reddit.com/r/adventofcode/comments/1hg38ah/2024_day_17_solutions/m2h2534/
# https://github.com/PetitCoinCoin/advent-of-code-24/blob/main/day_17.py
# 
# Genetic algorithms
# https://reddit.com/r/adventofcode/comments/1hg6orl/2024_day_17_part_2_did_anyone_else_solve_part_2/

import datetime
import aoc
import re
import z3

solution_start = datetime.datetime.now()

class VirtualMachine():
    def __init__(self, a, b, c, instructions):
        self.a, self.b, self.c = a, b, c
        self.instr = instructions
        self.ip = 0
        self.outputs = []

    def combo(self, operand): return {4: self.a, 5: self.b, 6: self.c}.get(operand, operand)
    def adv(self, operand): self.a = self.a >> self.combo(operand)
    def bxl(self, operand): self.b = self.b ^ operand
    def bst(self, operand): self.b = self.combo(operand) % 8
    def bxc(self, operand): self.b = self.b ^ self.c
    def bdv(self, operand): self.b = self.a >> self.combo(operand)
    def cdv(self, operand): self.c = self.a >> self.combo(operand)
    def jnz(self, operand): self.ip = operand - 2 if self.a else self.ip
    def out(self, operand): self.outputs.append(self.combo(operand) % 8)

    def run(self):
        while self.ip < len(self.instr):
            opcode, operand = self.instr[self.ip], self.instr[self.ip + 1]
            {
                0: self.adv, 1: self.bxl, 2: self.bst, 3: self.jnz,
                4: self.bxc, 5: self.out, 6: self.bdv, 7: self.cdv
            }[opcode](operand)
            self.ip += 2
        return ','.join(map(str, self.outputs))

class SymbolicVM(VirtualMachine):
    def __init__(self, a, b, c, instructions):
        super().__init__(a, b, c, instructions)
        self.solver = z3.Solver()
        self.a = z3.BitVec('a', 64)
        self.output_cnt = 0

    def jnz(self, operand):
        # Solution found and output length equals instruction length
        # Program is terminated by constraining register A to 0 to prevent jumps
        if self.output_cnt == len(self.instr):
            self.solver.add(self.a == 0)
            raise StopIteration
        self.ip = operand - 2

    def out(self, operand):
        # Solution not yet reached, constrain output to be the corresponding number in instructions
        if self.output_cnt < len(self.instr):
            self.solver.add(self.combo(operand) % 8 == self.instr[self.output_cnt])
            self.output_cnt += 1

    def run(self):
        a = self.a
        try:
            super().run()
        except StopIteration:   # All necesary solver constraints added. Begin solving
            # Keep solving until solution cannot go any lower
            valid_a = set()
            while self.solver.check() == z3.sat:
                valid_a.add(self.solver.model()[a].as_long())
                self.solver.add(a < self.solver.model()[a])
            return str(min(valid_a))
        raise SystemExit("Could not find solution for register A")

a, b, c, *instructions = map(int, re.findall(r"\d+", "".join(aoc.input(2024, 17))))

print("Part 1:", VirtualMachine(a, b, c, instructions).run())
print("Part 2:", SymbolicVM(a, b, c, instructions).run())

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
