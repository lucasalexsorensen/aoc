use std::cmp::Reverse;

use anyhow::Result;
use itertools::Itertools;
use utils::day_input;

fn main() -> Result<()> {
    let input = day_input!("2026", "01");
    let parsed_input = parse_input(input)?;
    println!("p1: {}", solve(&parsed_input, true));
    println!("p1: {}", solve(&parsed_input, false));
    Ok(())
}

type Counter = [usize; 1000];

fn parse_input(input: &str) -> Result<Counter> {
    input
        .lines()
        .map(str::parse::<usize>)
        .try_fold([0; 1000], |mut counts, i| {
            counts[i?] += 1;
            Ok(counts)
        })
}

fn solve(ctr: &Counter, p1: bool) -> usize {
    let sign: isize = if p1 { -1 } else { 1 };
    (0..ctr.len())
        .filter(|&i| ctr[i] > 0)
        .sorted_unstable_by_key(|&i| sign * ctr[i] as isize)
        .take(3)
        .product()
}

fn part_two() {}
