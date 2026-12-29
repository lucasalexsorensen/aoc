#[cfg(feature = "test")]
#[macro_export]
macro_rules! day_input {
    ($year:literal, $day:literal) => {
        include_str!(concat!(
            "../../../../test-data/y",
            $year,
            "/d",
            $day,
            ".txt"
        ))
    };
}

#[cfg(not(feature = "test"))]
#[macro_export]
macro_rules! day_input {
    ($year:literal, $day:literal) => {
        include_str!(concat!("../../../../data/y", $year, "/d", $day, ".txt"))
    };
}
