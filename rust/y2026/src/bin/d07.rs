use std::mem::zeroed;

use anyhow::Result;
use nalgebra::{self as na, DMatrix, MatrixXx2};
use rustc_hash::FxHashMap;
use utils::day_input;

fn main() -> Result<()> {
    let (p1, p2) = solve(day_input!("2026", "07"));
    println!("p1: {}", p1);
    println!("p2: {}", p2);
    Ok(())
}

fn solve(input: &str) -> (String, String) {
    let C = input.lines().count();
    let mut A = DMatrix::<f32>::zeros(C, C * 2);
    let mut b = MatrixXx2::<f32>::zeros(C);

    let mut nodes = FxHashMap::<&str, usize>::default();
    let mut idx = |key| {
        let next = nodes.len();
        *nodes.entry(key).or_insert(next)
    };

    for (i, line) in input.lines().enumerate() {
        let parts: Vec<_> = line.split_whitespace().collect();
        match parts.as_slice() {
            [node, _, _, D] => {
                // "N is at x,y" => N = (x,y)
                let (x, y) = D.split_once(',').unwrap();
                let (x, y) = (x.parse::<f32>().unwrap(), y.parse::<f32>().unwrap());
                let n = idx(*node);
                A[(i, n)] = 1.0;
                (b[(i, 0)], b[(i, 1)]) = (x, y);
            }
            [node, _, D, _, a] => {
                // "N is x,y from A" => N+(x,y) = A  => N-A = (x,y)
                let (x, y) = D.split_once(',').unwrap();
                let (x, y) = (x.parse::<f32>().unwrap(), y.parse::<f32>().unwrap());
                let (n, a) = (idx(*node), idx(*a));
                A[(i, n)] = 1.0;
                A[(i, a)] = -1.0;
                (b[(i, 0)], b[(i, 1)]) = (x, y);
            }
            [node, _, _, a, _, b] => {
                // "N is between A and B" => N = (A+B)/2 => 2N-A-B = 0
                let (n, a, b) = (idx(*node), idx(*a), idx(*b));
                A[(i, n)] = 2.0;
                A[(i, a)] = -1.0;
                A[(i, b)] = -1.0;
            }
            _ => panic!("Should never happen"),
        }
    }
    let sol = A
        .columns(0, nodes.len())
        .svd(true, true)
        .solve(&b, 1e-10)
        .unwrap();
    let idx = |k| nodes[k];
    let fmt = |k| {
        let i = idx(k);
        let (x, y) = (sol[(i, 0)], sol[(i, 1)]);
        format!("{x},{y}")
    };
    (fmt("SHOVEL"), fmt("X"))
}
