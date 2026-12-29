import Data.Array.Unboxed
import Data.Function ((&))
import Data.List (sortOn, tails)
import Data.Map qualified as Map
import Data.Set qualified as Set
import Data.Tuple (swap)
import Utils

main = do
  input <- readInput 2026 3
  let grid = makeGrid input
  print $ solve input

type Point = (Int, Int)

type Grid = UArray Point Bool

makeGrid :: String -> Grid
makeGrid input =
  listArray
    ((0, 0), (140, 140))
    [ch == '#' | line <- lines input, ch <- line]

pairs xs = [(a, b) | (a : rest) <- tails xs, b <- rest]

contains grid p = inRange (bounds grid) p && grid ! p

isSquare grid (a, b) = (contains grid (a |+| vecCW)) && (contains grid (b |+| vecCW))
  where
    vec = b |-| a
    vecCW = rotateCW vec

solve input = (allPairs & filter (\(a, b) -> snd a == snd b) & filter (isSquare grid) & length, allPairs & filter (isSquare grid) & length)
  where
    grid = makeGrid input
    allPairs = assocs grid & filter snd & map fst & sortOn swap & combinations2 & filter (\(a, b) -> fst a < fst b)
