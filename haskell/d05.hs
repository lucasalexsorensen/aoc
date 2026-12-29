import Data.Char (digitToInt)
import Data.Function ((&))
import Data.Sequence qualified as Q
import Data.Set qualified as S
import Numeric (showOct)
import Utils

main = do
  input <- readInput 2026 5
  let buttons = words input & map parseBtn
  print $ p1 buttons
  print $ p2 buttons

parseBtn :: String -> Int -> Int
parseBtn ['[', '*', n, ']'] acc = acc * digitToInt n
parseBtn ['[', '/', n, ']'] acc = acc `div` digitToInt n
parseBtn "[bksp]" acc = acc `quot` 10
parseBtn "[oct]" acc = read (showOct acc "")
parseBtn ['[', a, '-', '>', b, ']'] acc = show acc & replace a b & read
parseBtn ['[', n, ']'] acc = acc * 10 + digitToInt n

p1 :: [Int -> Int] -> Int
p1 buttons = [(b1 . b2 . b3) 0 | b1 <- buttons, b2 <- buttons, b3 <- buttons] & S.fromList & sum

explore buttons = go S.empty [0]
  where
    go seen [] = seen
    go seen (x : xs)
      | x >= 10000 || S.member x seen = go seen xs
      | otherwise =
          go (S.insert x seen) (map ($ x) buttons ++ xs)

p2 buttons = explore buttons & sum
