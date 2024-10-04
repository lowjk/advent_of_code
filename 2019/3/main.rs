// Could represent each wire as a set of points, e.g. [(0,0),(5,0),(5,1),(-10,1)]
// A range would be every set of points between those two points, e.g. between(0,0) and (5,0) would
// be (1,0), (2,0), (3,0), (4,0)
// An intersection can only be between a range that has a changing x and a range has a changing y
// Two check if two ranges intersect, check that the constant x is between the min and max of the
// other wire's y, and do the same for y in the x range
// So a wire with the range (0,0) - (5,0) would intersect with a wire with the range (1,2) - (1,-1)
// Since wire change direction every other range, once two ranges that can be compared are
// identified, the first wire's range can be compared against every other of the other wire's range
// e.g. range 0 of wire A is A0, which can be compared against B1, thus by extension can be
// compared against B3, B5, B7, etc., while B2, B4, B6, etc. can be skipped

// For part 2, consider updating Range2D to store ranges as tuples in the following manner
// struct Range2D<T>
// where
//     T: Num + Signed + Copy
// {
//     x: (T, T),   // (start, end) inclusive
//     y: (T, T),
// }
//
// Later, convert to range for the contains() method
//
use aoc::{self, Point, Range2D};
use std::time::Instant;

fn main() {
    let now = Instant::now();

    let mut lines = aoc::input(2019, 3).expect("No valid input given");
    
    let a = get_ranges(&get_directions(&mut lines));
    let b = get_ranges(&get_directions(&mut lines));
    
    let intersections = find_intersections(&a, &b);
    
    let min_distance = intersections
        .iter()
        .map( |(x, _)| x.magnitude(1) )
        .filter( |&x| x != 0 )
        .min()
        .unwrap();

    println!("Part 1: {min_distance}");

    let min_steps = intersections
        .iter()
        .map( |(_, x)| x )
        .filter( |&x| *x != 0 )
        .min()
        .unwrap();

    println!("Part 2: {min_steps}");

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

fn get_directions(lines: &mut impl Iterator<Item = String>) -> Vec<String> {
    lines.next()
        .expect("Not enough lines")
        .split(',')
        .map( |x| x.to_string() )
        .collect()
}

fn get_ranges (directions: &[String]) -> Vec<Range2D<i32>> {
    let points = get_corners(&directions);
    points.iter()
        .zip(points.iter().skip(1))
        .map( |(p1, p2)| Range2D::from(&p1, &p2) )
        .collect()
}

fn get_corners(directions: &[String]) -> Vec<Point<i32>> {
    let mut corners = vec![Point::new(0, 0)];   // Assume origin is (0, 0)

    for direction in directions {
        let (dx, dy) = parse_direction(&direction);
        let prev = &corners[corners.len()-1];
        corners.push(Point::new(prev.x + dx, prev.y + dy));
    }
    
    assert_eq!(directions.len(), corners.len() - 1);
    corners
}

fn parse_direction(direction: &str) -> (i32, i32) {
    let mut iter = direction.chars();

    let (dx, dy) = match iter.next().unwrap() {
        'U' => ( 0,  1),
        'D' => ( 0, -1),
        'L' => (-1,  0),
        'R' => ( 1,  0),
        _ => panic!("Invalid direction"),
    };
    let mag: i32 = iter.as_str().parse().expect("Not a number");
    (mag * dx, mag * dy)
}

fn find_intersections(wire_a: &[Range2D<i32>], wire_b: &[Range2D<i32>]) -> Vec<(Point<i32>, i32)> {
    let mut intersections: Vec<(Point<i32>, i32)> = Vec::new();
    let mut steps_a = 0;
    for range_a in wire_a {
        let mut wire_b = wire_b.iter();
        let mut steps_b = 0;
        while let Some(range_b) = wire_b.next() {
            // Extend both ranges to get their line intersection,
            // and see if that intersection lies within both ranges
            if range_a.x.0 == range_a.x.1 && range_b.y.0 == range_b.y.1 {
                let x = range_a.x.0;
                let y = range_b.y.0;
                let p = Point::new(x, y);
                if range_a.contains(&p) && range_b.contains(&p) {
                    let steps = (p.y - range_a.y.0).abs() + (p.x - range_b.x.0).abs();
                    intersections.push( (p, steps + steps_a + steps_b) )
                };
            } else if range_a.y.0 == range_a.y.1 && range_b.x.0 == range_b.x.1 {
                let x = range_b.x.0;
                let y = range_a.y.0;
                let p = Point::new(x, y);
                if range_a.contains(&p) && range_b.contains(&p) {
                    let steps = (p.x - range_a.x.0).abs() + (p.y - range_b.y.0).abs();
                    intersections.push( (p, steps + steps_a + steps_b) )
                };
            }

            steps_b += get_steps(&range_b);
        }

        steps_a += get_steps(&range_a);
    }

    intersections
}

fn get_steps(range: &Range2D<i32>) -> i32 {
    if range.x.0 == range.x.1 {
        (range.y.1 - range.y.0).abs()
    } else if range.y.0 == range.y.1 {
        (range.x.1 - range.x.0).abs()
    } else {
        panic!("Not a line range")
    }
}
