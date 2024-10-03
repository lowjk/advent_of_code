use aoc;

fn main() {
    let line = aoc::input(2019, 4).expect("No valid input found").next().unwrap();
    let mut range = line.split('-');
    let lower: i32 = range.next().unwrap().parse().unwrap();
    let upper: i32 = range.next().unwrap().parse().unwrap();

    dbg!(lower);
    dbg!(upper);

    let (part_1, part_2) = valid_passwords(lower, upper);

    println!("Part 1: {part_1}");
    println!("Part 2: {part_2}");
    
//    let validities: Vec<Validity> = (lower..(upper+1)).map( |x| is_valid(x) ).collect();
//    println!("Part 1: {}", validities.iter().filter( |&x| *x != Validity::Invalid ).count());
//    println!("Part 2: {}", validities.iter().filter( |&x| *x == Validity::PartOneAndTwo ).count());
}

fn valid_passwords(lower: i32, upper: i32) -> (i32, i32) {
    let mut part_1 = 0;
    let mut part_2 = 0;

    let mut num = lower;

    'pwd_loop: while num <= upper {
        if num - lower < 100 {
            dbg!(num);
        }
        let mut pwd = num;
        
        // Ascending
        let mut place = 0;
        let mut last = 10;

        // Number repeating conditions
        let mut chain = 1;
        let mut same_digits = false;
        let mut chain_length_two = false;

        while pwd > 0 {
            // Ascending portion
            let digit = pwd % 10;

            if digit > last {
                // Skip range of numbers depending on the place
                dbg!(place);
                num += 10_i32.pow(place - 1);
                continue 'pwd_loop;
            }

            pwd /= 10;
            place += 1;

            // Adjacent digits same
            if !chain_length_two {
                if digit == last {
                    // Increment chain length
                    same_digits = true;
                    chain += 1;
                } else if chain == 2 {
                    // Chain terminated and length is 2. Good to go
                    chain_length_two = true;
                } else {
                    // Terminate chain
                    chain = 1;
                }
            }

            last = digit;
        }

        if chain_length_two || chain == 2 {
            part_1 += 1;
            part_2 += 1;
        } else if same_digits {
            part_1 += 1;
        }

        num += 1;
    }

    (part_1, part_2)
}

#[derive(PartialEq, Debug)]
enum Validity {
    Invalid,
    PartOne,
    PartOneAndTwo,
}
// Three return
fn is_valid(mut pwd: i32) -> Validity {
    let mut last = 10;
    let mut chain = 1;

    // Boolean conditions
    let mut same_digits = false;
    let mut chain_length_two = false;
    while pwd > 0 {
        let digit = pwd % 10;
        if digit > last { return Validity::Invalid };
        pwd /= 10;

        if !chain_length_two {
            if digit == last {
                // Increment chain length
                same_digits = true;
                chain += 1;
            } else if chain == 2 {
                // Chain terminated and length is 2. Good to go
                chain_length_two = true;
            } else {
                // Terminate chain
                chain = 1;
            }
        }

        last = digit;
    }

    if chain_length_two || chain == 2 {
        Validity::PartOneAndTwo
    } else if same_digits {
        Validity::PartOne
    } else {
        Validity::Invalid
    }
}

#[cfg(test)]
mod test {
    use super::*;
    
    #[test]
    fn examples() {
        assert_eq!(is_valid(111111), Validity::PartOne);
        assert_eq!(is_valid(223450), Validity::Invalid);
        assert_eq!(is_valid(123789), Validity::Invalid);
        assert_eq!(is_valid(112233), Validity::PartOneAndTwo);
        assert_eq!(is_valid(123444), Validity::PartOne);
        assert_eq!(is_valid(111122), Validity::PartOneAndTwo);
    }
}
