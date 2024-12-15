import argparse
import sys
import os
from pathlib import Path

def parse_command_line_args():
    parser = argparse.ArgumentParser(
                        prog="AOC command line input reader",
                        description="Reads input from file provided on command line if provided, otherwise uses standard AOC input")
    parser.add_argument("filename", nargs='?')
    args = parser.parse_args()
    return args.filename

def input(year, day):
    file = parse_command_line_args()
    if file is None:
        inputs_dir = f"{Path.home()}/advent_of_code/inputs"
        file = f"{inputs_dir}/{year}/{day}/input"
#        input_parent_dir = "."
#        layer = 3
#        while not Path(f"{input_parent_dir}/inputs").is_dir():
#            input_parent_dir += "/.."
#            if layer <= 0:
#                sys.exit("Could not find AOC inputs folder")
#            layer -= 1
#        file = f"{input_parent_dir}/inputs/{year}/{day}/input"
    
    if not Path(file).is_file():
        sys.exit(f"Could not find input file: {file}")

    with open(file, 'r') as fh:
        for line in fh:
            yield line.rstrip('\n')
