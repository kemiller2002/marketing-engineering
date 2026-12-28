/// Pure functions for the two simulations. No input or output here.
module Stats

open System

let mean (xs: float list) = List.average xs

let sd (xs: float list) =
    let m = mean xs
    sqrt (List.sumBy (fun x -> (x - m) ** 2.0) xs / float (List.length xs - 1))

let rec pairs items =
    match items with
    | [] -> []
    | first :: rest -> List.map (fun other -> first, other) rest @ pairs rest

/// Share of positions where two answer lists match and the answer counts.
let agreement counts (a: 'a list) (b: 'a list) =
    List.map2 (fun x y -> if x = y && counts x then 1.0 else 0.0) a b |> mean

/// Cohen's kappa. None when both raters used one answer throughout.
let kappa (a: 'a list) (b: 'a list) =
    let share x xs = float (List.length (List.filter ((=) x) xs)) / float (List.length xs)
    let luck = List.distinct (a @ b) |> List.sumBy (fun x -> share x a * share x b)
    if luck >= 1.0 then None else Some((agreement (fun _ -> true) a b - luck) / (1.0 - luck))

/// Percentile interval from resampling items with replacement. The seed makes it repeatable.
let bootstrap seed rounds (statistic: 'a list -> float) (items: 'a list) =
    let pool = List.toArray items
    let random = Random(seed: int)
    let draws =
        List.init rounds (fun _ -> List.init pool.Length (fun _ -> pool[random.Next pool.Length]) |> statistic)
        |> List.sort
        |> List.toArray
    draws[int (0.025 * float rounds)], draws[int (0.975 * float rounds)]

type Rating = { Person: string; Rater: string; Version: string; Score: float }

type Gain = { Value: float; Low: float; High: float; PerPerson: (string * float) list }

/// Two-sided 95% t value, by the Cornish-Fisher expansion. Good to about 0.01 from 5 degrees of freedom up.
let tValue freedom =
    let z, v = 1.959964, float freedom
    z + (z ** 3.0 + z) / (4.0 * v) + (5.0 * z ** 5.0 + 16.0 * z ** 3.0 + 3.0 * z) / (96.0 * v * v)

/// Gain in units of the spread of single ratings, after removing each rater's own average.
let gain (ratings: Rating list) =
    let raterMean = ratings |> List.groupBy _.Rater |> List.map (fun (r, xs) -> r, xs |> List.map _.Score |> mean) |> Map.ofList
    let centered = ratings |> List.map (fun x -> { x with Score = x.Score - raterMean[x.Rater] })
    let cells = centered |> List.groupBy (fun x -> x.Person, x.Version)
    let page = cells |> List.map (fun (key, xs) -> key, xs |> List.map _.Score |> mean) |> Map.ofList
    // Spread of single ratings within each version, so the gain itself does not inflate it.
    let versionMean = centered |> List.groupBy _.Version |> List.map (fun (v, xs) -> v, xs |> List.map _.Score |> mean) |> Map.ofList
    let spread = centered |> List.map (fun x -> x.Score - versionMean[x.Version]) |> sd
    let perPerson =
        ratings |> List.map _.Person |> List.distinct |> List.sort
        |> List.map (fun p -> p, (page[p, "method"] - page[p, "free"]) / spread)
    let values = List.map snd perPerson
    let half = tValue (values.Length - 1) * sd values / sqrt (float values.Length)
    { Value = mean values; Low = mean values - half; High = mean values + half; PerPerson = perPerson }

let decide unsupported g =
    if g.Value >= 0.25 && g.Low > 0.0 && unsupported = 0 then "go"
    elif g.High < 0.25 then "stop"
    else "inconclusive"

/// Which version each rater sees: every page gets the same number of raters and every rater half of each version.
let version person rater = if (person + rater + (person - 1) / 8) % 2 = 0 then "method" else "free"
