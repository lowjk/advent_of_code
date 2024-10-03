use aoc;

fn main() {
    let line = aoc::input(2019, 4).expect("No valid input found").next().unwrap();
    let mut range = line.split('-');
    let lower: i32 = range.next().unwrap().parse().unwrap();
    let upper: i32 = range.next().unwrap().parse().unwrap();
    
    let valid_pwds: Vec<i32> = (lower..(upper + 1)).filter( |&x| fit_part_1(x) ).collect();
    println!("Part 1: {}", valid_pwds.len());
    let valid_pwds: Vec<i32> = valid_pwds.into_iter().filter( |&x| fit_part_2_extra(x) ).collect();
    println!("Part 2: {}", valid_pwds.len());
}

fn get_digits(mut pwd: i32) -> Vec<i32> {
    let mut digits: Vec<i32> = Vec::new();
    while pwd > 0 {
        digits.push(pwd % 10);
        pwd /= 10;
    }
    digits
}

fn fit_part_1(pwd: i32) -> bool {
    let digits = get_digits(pwd);
    let mut same_digits = false;
    for i in 0..5 {
        let d      = &digits[i];
        let d_next = &digits[i+1];
        if d < d_next { return false };
        if d == d_next { same_digits = true };
    }

    same_digits
}

fn fit_part_2_extra(pwd: i32) -> bool {
    let digits = get_digits(pwd);
    let mut chain = 1;
    for i in 0..5 {
        let d      = &digits[i];
        let d_next = &digits[i+1];
        if d == d_next {
            // Increment chain length
            chain += 1;
        } else if chain == 2 {
            // Chain terminated and length is 2. Good to go
            return true;
        } else {
            // Terminate chain
            chain = 1;
        }
    }
    // Final check
    chain == 2
}

#[cfg(test)]
mod test {
    use super::*;
    
    #[test]
    fn part_1_example() {
        assert!( fit_part_1(111111));
        assert!(!fit_part_1(223450));
        assert!(!fit_part_1(123789));
    }

    #[test]
    fn part_2_example() {
        assert!( (fit_part_1(112233) && fit_part_2_extra(112233)));
        assert!(!(fit_part_1(123444) && fit_part_2_extra(123444)));
        assert!( (fit_part_1(111122) && fit_part_2_extra(111122)));
    }
}
