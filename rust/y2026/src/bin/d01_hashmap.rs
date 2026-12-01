use anyhow::Result;
use itertools::Itertools;
use rustc_hash::FxHashMap;
use utils::day_input;

fn main() -> Result<()> {
    let input = day_input!("2026", "01");
    let parsed_input = parse_input(input)?;
    println!("p1: {}", solve(&parsed_input, true));
    println!("p1: {}", solve(&parsed_input, false));
    Ok(())
}

type Counter = FxHashMap<usize, usize>;

fn parse_input(input: &str) -> Result<Counter> {
    input.lines().map(str::parse::<usize>).try_fold(
        FxHashMap::with_capacity_and_hasher(1000, rustc_hash::FxBuildHasher),
        |mut counts, i| {
            *counts.entry(i?).or_default() += 1;
            Ok(counts)
        },
    )
}

fn solve(ctr: &Counter, p1: bool) -> usize {
    let sign: isize = if p1 { -1 } else { 1 };
    ctr.iter()
        .sorted_unstable_by_key(|entry| sign * *entry.1 as isize)
        .map(|entry| entry.0)
        .take(3)
        .product()
}
