use anyhow::Result;
use itertools::Itertools;
use utils::day_input;

const SEQUENCE: &str = "roygbv";

fn main() -> Result<()> {
    let program = day_input!("2026", "02");
    println!("p1: {}", program_cost(program));
    let orders = SEQUENCE.chars().permutations(SEQUENCE.len());
    println!(
        "p2: {}",
        orders
            .map(|o| {
                let sorted_program = program
                    .chars()
                    .sorted_by_key(|&c| o.iter().position(|&x| x == c).unwrap())
                    .collect::<String>();
                program_cost(&sorted_program)
            })
            .max()
            .unwrap()
    );
    Ok(())
}

fn dist(a: char, b: char) -> isize {
    let mut diff = SEQUENCE.find(b).unwrap() as isize - SEQUENCE.find(a).unwrap() as isize;
    if diff <= 0 {
        diff += SEQUENCE.len() as isize;
    }
    diff
}

fn program_cost(program: &str) -> isize {
    std::iter::once('r')
        .chain(program.chars())
        .tuple_windows()
        .map(|(a, b)| dist(a, b))
        .sum()
}
