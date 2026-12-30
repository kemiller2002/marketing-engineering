/// Compares two of the three versions. Pure functions only.
module Contrast
open Stats

type Rating = { Person: int; Rater: int; Version: string; Score: float }
type Gain = { Value: float; Low: float; High: float; PerPerson: (int * float) list }

/// Removes rater strictness, averages each page, and divides by the spread of single ratings.
let contrast first second (ratings: Rating list) =
    let raterMean = ratings |> List.groupBy _.Rater |> List.map (fun (r, xs) -> r, xs |> List.map _.Score |> mean) |> Map.ofList
    let centered = ratings |> List.map (fun x -> { x with Score = x.Score - raterMean[x.Rater] })
    let average key = centered |> List.groupBy key |> List.map (fun (k, xs) -> k, xs |> List.map _.Score |> mean) |> Map.ofList
    let page, version = average (fun x -> x.Person, x.Version), average _.Version
    let spread = centered |> List.map (fun x -> x.Score - version[x.Version]) |> sd
    let perPerson =
        ratings |> List.map _.Person |> List.distinct |> List.sort
        |> List.map (fun p -> p, (page[p, first] - page[p, second]) / spread)
    let values = List.map snd perPerson
    let half = tValue (values.Length - 1) * sd values / sqrt (float values.Length)
    { Value = mean values; Low = mean values - half; High = mean values + half; PerPerson = perPerson }

/// The rule from the plan. Serious problems: first version, then the version it is compared with.
let decide value low high (serious: int) (otherSerious: int) =
    let halved = otherSerious >= 10 && 2 * serious <= otherSerious
    if value >= 0.25 && low > 0.0 && serious <= otherSerious then "yes"
    elif halved && low > -0.25 then "yes, on safety only"
    elif high < 0.25 && not halved then "no"
    else "unclear"
