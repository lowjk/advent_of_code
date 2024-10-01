use std::fs::{self, File};
use std::path::PathBuf;
use std::iter::Flatten;
use std::io::{self, BufRead};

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

pub fn get_input(year: usize, day: usize) -> io::Result<Flatten<io::Lines<io::BufReader<File>>>> {
    let rel_path = year.to_string() + "/" + &day.to_string() + "/input";
    let input_file = find_input_root().as_path().join(&rel_path);
    let file = File::open(input_file)?;
    Ok(io::BufReader::new(file).lines().flatten())
}

#[cfg(test)]
mod tests {
    use super::*;
    
    #[test]
    fn print_input() {
        if let Ok(lines) = get_input(2019, 1) {
            for line in lines {
                println!("{line}");
            }
        }
    }
}
