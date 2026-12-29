import Utils

main = do
  input <- readInput 2026 8
  print $ solve input

solve input = (solution p1, solution p2)
  where
    (seed, start, len) = parse input
    s = length seed
    p1 = 0
    p2 = 100000000000000
    solution o = map ((seed !!) . subtract 1 . resolveIndex s) [o + start .. o + start + len - 1]

parse :: String -> (String, Int, Int)
parse input = (seed, read start, read len)
  where
    [_, seed, _, _, start, _, _, len] = words input

sector s i = (sec, offset)
  where
    disc = 8 * (i - 1) - 8 * s + 1
    sec = (1 + isqrt (disc)) `div` 2
    sec_start_idx = s + (sec) * (sec - 1) `div` 2
    offset = i - sec_start_idx - 1

resolveIndex s i
  | i <= s = i
  | otherwise = resolveIndex s nextI
  where
    (sec, offset) = sector s i
    nextI = 2 * sec - 1 - offset
