use anyhow::Result;
use itertools::Itertools;
use rustc_hash::FxHashSet;
use smallvec::SmallVec;
use std::collections::VecDeque;
use utils::{Grid, Point, day_input, point::ORTHOGONAL};

fn main() -> Result<()> {
    let raw_grids: Vec<_> = day_input!("2026", "10").split("\n\n").collect();

    println!(
        "p2: {:?}",
        raw_grids.into_iter().map(solve).product::<usize>()
    );
    Ok(())
}

type PointSet = SmallVec<[Point; 12]>;

fn solve(raw_grid: &str) -> usize {
    let grid = Grid::parse(raw_grid);
    let robots: PointSet = grid
        .iter()
        .filter(|(_, c)| *c == b'@')
        .map(|(p, _)| p)
        .sorted_unstable()
        .collect();
    let shelters: PointSet = grid
        .iter()
        .filter(|(_, c)| *c == b'S')
        .map(|(p, _)| p)
        .sorted_unstable()
        .collect();

    let mut visited: FxHashSet<PointSet> = FxHashSet::default();
    let mut queue: VecDeque<(PointSet, usize)> = VecDeque::new();
    queue.push_back((robots, 0));

    let mut hi = 0;
    while let Some((p, len)) = queue.pop_front() {
        if len > hi {
            dbg!(hi);
            hi = len;
        }
        if p == shelters {
            return len;
        }
        for d in ORTHOGONAL {
            let next_p: PointSet = p
                .iter()
                .map(|r| {
                    if grid.get(*r + d).unwrap_or(b'#') == b'#' {
                        *r
                    } else {
                        *r + d
                    }
                })
                .sorted_unstable()
                .collect();
            if p == next_p {
                continue;
            }
            if visited.insert(next_p.clone()) {
                queue.push_back((next_p, len + 1))
            }
        }
    }
    0
}

// #[cfg(test)]
// mod tests {
//     use super::*;
//
//     #[test]
//     fn test_smolset() {
//         let mut a = SmolSet::default();
//         a.add(2);
//         a.add(2);
//         a.add(4);
//         assert!(!a.contains(0));
//         assert!(!a.contains(1));
//         assert!(a.contains(2));
//         assert!(!a.contains(3));
//         assert!(a.contains(4));
//         assert!(!a.contains(5));
//     }
// }
