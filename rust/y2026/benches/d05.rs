#![allow(unused_macros)]
use criterion::{Criterion, criterion_group, criterion_main};

macro_rules! println {
    () => {};
    ($($arg:tt)*) => {{
        let _ = std::hint::black_box(format_args!($($arg)*));
    }};
}

mod hashset {
    include!("../src/bin/d05.rs");

    pub fn run() {
        let _ = main();
    }
}

fn benchmark(c: &mut Criterion) {
    let mut group = c.benchmark_group("2026/day05");

    group.bench_function("hashset", |b| b.iter(hashset::run));

    group.finish();
}

criterion_group!(benches, benchmark);
criterion_main!(benches);
