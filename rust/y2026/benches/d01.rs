#![allow(unused_macros)]
use criterion::{Criterion, criterion_group, criterion_main};

macro_rules! println {
    () => {};
    ($($arg:tt)*) => {{
        let _ = std::hint::black_box(format_args!($($arg)*));
    }};
}
macro_rules! print {
    ($($arg:tt)*) => { println!($($arg)*) };
}
macro_rules! eprintln {
    ($($arg:tt)*) => { println!($($arg)*) };
}
macro_rules! eprint {
    ($($arg:tt)*) => { println!($($arg)*) };
}

mod arr {
    include!("../src/bin/d01_arr.rs");

    pub fn run() {
        let _ = main();
    }
}

mod hashmap {
    include!("../src/bin/d01_hashmap.rs");

    pub fn run() {
        let _ = main();
    }
}

fn benchmark(c: &mut Criterion) {
    let mut group = c.benchmark_group("2026/day01");

    group.bench_function("arr", |b| b.iter(arr::run));
    group.bench_function("hashmap", |b| b.iter(hashmap::run));

    group.finish();
}

criterion_group!(benches, benchmark);
criterion_main!(benches);
