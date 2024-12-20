use aoc;
use std::time::Instant;
use std::collections::HashMap;

fn main() {
    let now = Instant::now();

    let lines = aoc::input(2024, 20).expect("No valid input given");
    let mut grid: Vec<Vec<char>> = vec![];
    let mut s = [0i32, 0];
    let mut e = [0i32, 0];
    for (i, line) in lines.enumerate() {
        let mut row = vec![];
        for (j, c) in line.chars().enumerate() {
            row.push(c);
            if c == 'S' { s = [i as i32, j as i32]; }
            if c == 'E' { e = [i as i32, j as i32]; }
        }
        grid.push(row);
    }

    let path = find_path(&grid, &s, &e);

    let track: HashMap<[i32; 2], i32> = path
        .iter()
        .enumerate()
        .map(|(t, &p)| (p, t as i32))
        .collect();

    println!("Part 1: {}", get_cheat_count(&track, 2));
    println!("Part 2: {}", get_cheat_count(&track, 20));

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

fn find_path(grid: &Vec<Vec<char>>, start: &[i32; 2], end: &[i32; 2]) -> Vec<[i32; 2]> {
    let mut prev = [i32::MAX, i32::MAX];
    let mut p = start.clone();
    let mut path = vec![];
    while p != *end {
        path.push(p.clone());
        for d in [[0, 1], [1, 0], [0, -1], [-1, 0]] {
            let p_next = [p[0] + d[0], p[1] + d[1]];
            if grid[p_next[0] as usize][p_next[1] as usize] != '#' && p_next != prev {
                (prev, p) = (p, p_next);
                break;
            }
        }
    }
    path.push(end.clone());
    path
}

fn get_cheat_count(track: &HashMap<[i32; 2], i32>, max_duration: i32) -> i32 {
    let mut n = 0;
    for cheat_start in track.keys() {
        for dx in -max_duration..=max_duration {
            for dy in -(max_duration - dx.abs())..=max_duration - dx.abs() {
                let cheat_end = [cheat_start[0] + dx, cheat_start[1] + dy];
                let old_time = match track.get(&cheat_end) {
                    Some(&time) => time,
                    None => continue,
                };
                let new_time = track[cheat_start] + dx.abs() + dy.abs();
                let time_saved = old_time - new_time;
                if time_saved >= 100 {
                    n += 1;
                }
            }
        }
    }
    n
}
