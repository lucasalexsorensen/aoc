use anyhow::Result;
use itertools::{Itertools, iproduct};
use rustc_hash::{FxBuildHasher, FxHashSet};
use std::collections::VecDeque;
use utils::day_input;

enum Button {
    Append(usize),
    Multiply(usize),
    Divide(usize),
    Replace { a: char, b: char },
    Octal,
    Backspace,
}

impl Button {
    fn apply(&self, val: usize) -> usize {
        let result = match self {
            Self::Append(a) => val * 10 + a,
            Self::Multiply(a) => val * a,
            Self::Divide(a) => val / a,
            Self::Replace { a, b } => val.to_string().replace(*a, &b.to_string()).parse().unwrap(),
            Self::Octal => format!("{val:o}").parse().unwrap(),
            Self::Backspace => val / 10,
        };
        result.min(9999)
    }
}

fn parse_input(input: &str) -> Result<Vec<Button>> {
    input.split_whitespace().map(parse_button).collect()
}

fn parse_button(button: &str) -> Result<Button> {
    Ok(match button.as_bytes()[1..] {
        [b'*', a, ..] => Button::Multiply((a - b'0') as usize),
        [b'/', a, ..] => Button::Divide((a - b'0') as usize),
        [b'o', ..] => Button::Octal,
        [b'b', ..] => Button::Backspace,
        [a, b'-', b'>', b, ..] => Button::Replace {
            a: a as char,
            b: b as char,
        },
        [a, ..] => Button::Append((a - b'0') as usize),
        _ => anyhow::bail!("Parsing error: {button}"),
    })
}

fn part_one(buttons: &[Button]) -> usize {
    iproduct!(buttons, buttons, buttons)
        .map(|(b1, b2, b3)| b3.apply(b2.apply(b1.apply(0))))
        .unique()
        .sum()
}

fn part_two(buttons: &[Button]) -> usize {
    let mut queue = VecDeque::from([0]);
    let mut seen = FxHashSet::default();
    while let Some(n) = queue.pop_front() {
        for btn in buttons {
            let next = btn.apply(n);
            if seen.insert(next) {
                queue.push_back(next);
            }
        }
    }
    seen.iter().sum()
}

fn main() -> Result<()> {
    let buttons = parse_input(day_input!("2026", "05"))?;
    println!("p1: {}", part_one(&buttons));
    println!("p2: {}", part_two(&buttons));

    Ok(())
}
