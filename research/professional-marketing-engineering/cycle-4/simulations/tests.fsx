#load "Stats.fsx"
open Stats

let near a b = abs (a - b) < 1e-6
let rating p r v s = { Person = p; Rater = r; Version = v; Score = s }
let same = [ for p in 1..6 do for r in 1..4 -> rating (string p) (string r) (if (p + r) % 2 = 0 then "method" else "free") (float (1 + (p * 3 + r) % 5)) ]
let raised = same |> List.map (fun x -> if x.Version = "method" then { x with Score = x.Score + 2.0 } else x)
let plan = [ for r in 1..8 -> [ for p in 1..40 -> version p r ] ]

let checks =
    [ "four raters make six pairs", pairs [ 1..4 ] |> List.length = 6
      "agreement ignores answers that do not count", near (agreement ((<>) "E") [ "A"; "E"; "B" ] [ "A"; "E"; "C" ]) (1.0 / 3.0)
      "kappa is 1 for perfect agreement", kappa [ 1; 2; 1 ] [ 1; 2; 1 ] = Some 1.0
      "kappa is 0 at luck", kappa [ 1; 1; 2; 2 ] [ 1; 2; 1; 2 ] |> Option.exists (near 0.0)
      "kappa has no value when one answer is used", kappa [ 1; 1 ] [ 1; 1 ] = None
      "t value for 39 degrees of freedom", abs (tValue 39 - 2.0227) < 0.001
      "adding points to one version raises the gain", (gain raised).Value > (gain same).Value + 0.5
      "a strict rater does not change the gain",
      near (gain same).Value (gain (same |> List.map (fun x -> if x.Rater = "1" then { x with Score = x.Score - 3.0 } else x))).Value
      "each rater sees 20 pages of each version", plan |> List.forall (fun xs -> xs |> List.filter ((=) "method") |> List.length = 20)
      "each page gets four raters", [ 0..39 ] |> List.forall (fun p -> plan |> List.filter (fun xs -> xs[p] = "method") |> List.length = 4) ]

checks |> List.iter (fun (name, ok) -> printfn "%s %s" (if ok then "ok  " else "FAIL") name)
exit (if List.forall snd checks then 0 else 1)
