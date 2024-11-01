use std::time::Instant;
use std::collections::{HashMap, HashSet, BinaryHeap};
use std::cmp::Ordering;
use std::{
    fs::File,
    io::{prelude::*, BufReader},
};

type NodeMap = HashMap<String, HashMap<String, i32>>;

fn main() {
    let now = Instant::now();

    // let lines = aoc::input(2019, 6).expect("No valid input given");

    let file = File::open("input.txt").expect("no such file");
    let buf = BufReader::new(file);
    let mut lines = buf.lines().map(|l| l.expect("Could not parse line"));
    let mut nodes = build_nodes(&mut lines);

    bfs(&mut nodes, "COM", None);
    println!("Part 1: {}", nodes.get("COM").unwrap().values().sum::<i32>());

    bfs(&mut nodes, "YOU", Some("SAN"));
    println!("Part 2: {}", nodes.get("YOU").unwrap().get("SAN").unwrap() - 2);

    let total_time = now.elapsed();
    println!("Total time: {}μs", total_time.as_micros());
}

#[derive(Debug, Clone, Eq, PartialEq)]
struct State {
    cost: i32,
    position: String,
}

// The priority queue depends on `Ord`.
// Explicitly implement the trait so the queue becomes a min-heap
// instead of a max-heap.
impl Ord for State {
    fn cmp(&self, other: &Self) -> Ordering {
        // Notice that we flip the ordering on costs.
        // In case of a tie we compare positions - this step is necessary
        // to make implementations of `PartialEq` and `Ord` consistent.
        other.cost.cmp(&self.cost)
            .then_with(|| self.position.cmp(&other.position))
    }
}

// `PartialOrd` needs to be implemented as well.
impl PartialOrd for State {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

fn build_nodes(lines: &mut impl Iterator<Item = String>) -> NodeMap {
    let mut nodes: NodeMap = HashMap::new();

    for line in lines {
        let mut node_pair = line.split(')');
        let src = node_pair.next().unwrap().to_string();
        let dest = node_pair.next().unwrap().to_string();
        let orbits = nodes.entry(src.clone()).or_insert(HashMap::new());
        (*orbits).insert(dest.clone(), 1);
        let orbits = nodes.entry(dest).or_insert(HashMap::new());
        (*orbits).insert(src, 1);
    }

    nodes
}

fn bfs(mut nodes: &mut NodeMap, start: &str, end: Option<&str>) -> Option<i32>{
    let mut visited: HashSet<String> = HashSet::new();
    visited.insert(start.to_string());

    let mut heap = BinaryHeap::new();
    let neighbours = nodes.get(&start[..]).unwrap_or_else( || panic!("Object {} does not exist", &start));
    for (obj, dist) in neighbours.iter() {
        heap.push(State { cost: *dist, position: obj.to_string() });
    }

    while let Some(State { cost, position }) = heap.pop() {
        if visited.contains(&position) {
            continue;
        }

        visited.insert(position.clone());

        add_node_cost(&mut nodes, start, &position, cost);

        if let Some(goal) = end {
            if position == goal {
                return Some(cost);
            }
        }

        let neighbours = nodes.get(&position).unwrap_or_else( || panic!("Object {} does not exist", &position));
        for (obj, dist) in neighbours.iter() {
            if visited.contains(obj) {
                continue;
            }
            heap.push(State { cost: cost + dist, position: obj.to_string() });
        }
    }

    None
}

fn add_node_cost(nodes: &mut NodeMap, start: &str, end: &str, cost: i32) -> () {
    *nodes
        .entry(start.to_string())
        .or_default()
        .entry(end.to_string())
        .or_default() = cost;

    *nodes
        .entry(end.to_string())
        .or_default()
        .entry(start.to_string())
        .or_default() = cost;
}
