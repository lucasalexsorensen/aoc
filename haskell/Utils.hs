module Utils where

import Data.List (tails)
import System.Environment (getArgs)
import Text.Printf (printf)

readInput :: Int -> Int -> IO String
readInput y d = do
  args <- getArgs
  let dir = if "-t" `elem` args then "test-data" else "data"
      path = printf "../%s/y%d/d%02d.txt" dir y d
  readFile path

(a, b) |+| (c, d) = (a + c, b + d)

(a, b) |-| (c, d) = (a - c, b - d)

rotateCW (r, c) = (c, -r)

rotateCCW (r, c) = (-c, r)

combinations 0 _ = [[]]
combinations _ [] = []
combinations k (x : xs)
  | k < 0 = []
  | otherwise =
      map (x :) (combinations (k - 1) xs)
        ++ combinations k xs

combinations2 :: [a] -> [(a, a)]
combinations2 xs =
  [(a, b) | (a : rest) <- tails xs, b <- rest]

isqrt :: (Integral a) => a -> a
isqrt = floor . sqrt . fromIntegral

replace :: Char -> Char -> String -> String
replace a b = map (\c -> if c == a then b else c)
