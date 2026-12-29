use anyhow::Result;
use itertools::Itertools;
use rustc_hash::FxHashSet;
use utils::{Grid, day_input};

fn main() -> Result<()> {
    let grid = Grid::parse(day_input!("2026", "03"));
    let points: FxHashSet<_> = grid
        .iter()
        .filter(|(_, c)| *c == b'#')
        .map(|(p, _)| p)
        .collect();

    let (p1, p2) = points
        .iter()
        .sorted_unstable_by_key(|p| (p.col, p.row))
        .array_combinations::<2>()
        .filter_map(|[a, b]| {
            if a.row < b.row {
                return None;
            }
            let vec_cw = (*b - *a).rotate_cw();
            if !points.contains(&(*a + vec_cw)) || !points.contains(&(*b + vec_cw)) {
                return None;
            }
            Some((1, (a.col == b.col) as usize))
        })
        .fold((0, 0), |(a, b), (x, y)| (a + x, b + y));

    println!("p1 {p1}");
    println!("p2 {p2}");

    Ok(())
}
