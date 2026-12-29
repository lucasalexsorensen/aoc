import Data.Function ((&))
import Data.List (elemIndex, permutations, sortBy, sortOn)
import Data.Maybe (fromJust)
import Utils

main = do
  input <- readInput 2026 2
  print $ solve input
  print $ solve2 input

seqChars :: String
seqChars = "roygbv"

distance :: (Char, Char) -> Int
distance (a, b) = (index b - index a - 1) `mod` n + 1
  where
    index a = fromJust $ elemIndex a seqChars
    n = length seqChars

pairwise xs = zip xs (drop 1 xs)

solve input = cost input

cost input = sum $ map distance $ pairwise ('r' : input)

solve2 :: String -> Int
solve2 input = maximum [cost (sortBySequence c input) | c <- permutations seqChars]
  where
    sortBySequence c = sortOn (\x -> fromJust (elemIndex x c))
