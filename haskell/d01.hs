import Data.Array.Unboxed
import Data.IntMap.Strict qualified as Map
import Data.List (sortOn)
import Utils

main = do
  input <- readInput 2026 1
  print $ solve input

solve :: String -> (Int, Int)
solve input = (prod3 $ reverse sorted, prod3 sorted)
  where
    counts = Map.fromListWith (+) [(read line, 1) | line <- lines input]
    sorted = map fst $ sortOn snd $ Map.toList counts
    prod3 = product . take 3
