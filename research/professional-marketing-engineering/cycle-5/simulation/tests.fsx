#load "../../cycle-4/simulations/Stats.fsx" "Design.fsx" "Contrast.fsx"
open Design
open Contrast

let pages = List.allPairs people versions
let countBy f = pages |> List.countBy f |> List.map snd
let score shift p r =
    let v = versionFor p r
    let extra = if v = "evidence" then shift else 0.0
    { Person = p; Rater = r; Version = v; Score = float ((p * 5 + r) % 4) + extra }
let ratings shift = List.allPairs people [ 1..9 ] |> List.map (fun (p, r) -> score shift p r)
let near a b = abs (a - b) < 1e-6
let checks =
    [ "120 labels, no repeats", pages |> List.distinctBy (fun (p, v) -> label p v) |> List.length = 120
      "each writer gets 30 pages", countBy (fun (p, v) -> writer p v) = [ 30; 30; 30; 30 ]
      "no writer gets a person twice", people |> List.forall (fun p -> versions |> List.distinctBy (writer p) |> List.length = 3)
      "each writer gets 9 to 11 pages of each version", pages |> List.countBy (fun (p, v) -> writer p v, v) |> List.forall (fun (_, n) -> n >= 9 && n <= 11)
      "each page gets three raters, one from each model",
      pages |> List.forall (fun (p, v) -> [ 1..9 ] |> List.filter (fun r -> versionFor p r = v) |> List.map model = [ "A"; "B"; "C" ])
      "each rater sees 13 or 14 pages of each version",
      [ 1..9 ] |> List.forall (fun r -> people |> List.countBy (fun p -> versionFor p r) |> List.forall (fun (_, n) -> n = 13 || n = 14))
      "a better version has a larger gain", (contrast "evidence" "resume" (ratings 1.0)).Value > (contrast "evidence" "resume" (ratings 0.0)).Value + 0.3
      "swapping versions flips the sign",
      near (contrast "evidence" "resume" (ratings 1.0)).Value (-(contrast "resume" "evidence" (ratings 1.0)).Value)
      "clear gain, equal safety: yes", decide 0.5 0.2 0.8 5 5 = "yes"
      "clear gain, less safe: unclear", decide 0.5 0.2 0.8 9 5 = "unclear"
      "no gain, equal safety: no", decide 0.05 -0.1 0.2 10 10 = "no"
      "no gain, serious problems halved: yes on safety", decide 0.05 -0.1 0.2 5 12 = "yes, on safety only"
      "few problems to start with: halving does not count", decide 0.05 -0.1 0.2 1 4 = "no" ]
checks |> List.iter (fun (name, ok) -> printfn "%s %s" (if ok then "ok  " else "FAIL") name)
exit (if List.forall snd checks then 0 else 1)
