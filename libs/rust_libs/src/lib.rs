//! Returns an iterator for the Advent of Code input data cached in the current or parent directories

use std::fs::{self, File};
use std::path::{Path, PathBuf};
use std::io::{self, BufRead};
use std::env;
use std::error::Error;

// Specified a trait implementation for the return value so that if the function needs to be
// updated, other types such as Vec<String> are also valid
pub fn get_input (year: usize, day: usize) -> Result<impl Iterator<Item = String>, Box<dyn Error>> {
    let input_file = match parse_args(env::args()) {
        Some(path) => path, // Use input file if provided as an argument
        None => {           // Otherwise, retrieve input data for that year and day
            let rel_path = year.to_string() + "/" + &day.to_string() + "/input";
            find_input_root().as_path().join(&rel_path)
        }
    };

    let file = File::open(&input_file)?;
    Ok(io::BufReader::new(file).lines().flatten())
}

fn find_input_root() -> PathBuf {
    // Recurse through parent directory four times since maximum nesting is 4 levels deep
    let mut dir = String::from('.');
    for _ in 0..4 {
        let entries = fs::read_dir(&dir).unwrap();

        for entry in entries {
            if let Ok(entry) = entry {
                let file_name: String = entry.file_name().into_string().unwrap();
                if file_name == "inputs" {
                    return entry.path();
                }
            }
        }

        dir += "/..";
    }

    panic!("Could not find Advent of Code 'input' folder");
}

fn parse_args(mut args: impl Iterator<Item = String>) -> Option<PathBuf> {
    args.next();    // Skip first argument which is the name of the executable
    let filepath = match args.next() {
        Some(path) => path,
        None => return None,
    };
    let filepath = Path::new(&filepath);
    if filepath.exists() {
        Some(filepath.to_path_buf())
    } else {
        None
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    
    #[test]
    fn print_input() {
        if let Ok(lines) = get_input(2020, 25) {
            for line in lines {
                println!("{line}");
            }
        }
    }

    #[test]
    fn sum_input() {
        if let Ok(lines) = get_input(2020, 25) {
            let mut sum = 0;
            for line in lines {
                println!("{line}");
                sum += line.parse::<i32>().unwrap();
            }
            println!("Sum: {sum}");
        }
    }

    #[test]
    fn get_input_path() {
        let args = vec!["_", "../../inputs/2020/25/input"];  // This input should exist in the hierarchy
        let args = args.iter().map( |&x| x.to_string() ); 
        assert_eq!(parse_args(args), Some(PathBuf::from(r"../../inputs/2020/25/input")));
    }
}
