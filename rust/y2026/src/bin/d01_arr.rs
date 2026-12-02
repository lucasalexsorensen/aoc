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
    let mut counts = [0; 1000];
    input.lines().try_for_each(|i| {
        let idx = i.parse::<usize>()?;
        counts[idx] += 1;
        Ok::<_, anyhow::Error>(())
    })?;
    Ok(counts)
}

fn solve(ctr: &Counter, p1: bool) -> usize {
    let sign: isize = if p1 { -1 } else { 1 };
    (0..ctr.len())
        .filter(|&i| ctr[i] > 0)
        .k_smallest_by_key(3, |&i| sign * ctr[i] as isize)
        .product()
}
