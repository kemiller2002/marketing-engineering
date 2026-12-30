/// The decision rule from the plan. Pure functions only.
module Decide
open Stats

type Appeal = { Value: float; Low: float; High: float }

/// Serious problems per person: this version, then the other. The range comes from resampling people.
let safer (mine: int list) (others: int list) =
    let a, b = List.sum mine, List.sum others
    let _, high = List.map2 (fun x y -> float (x - y)) mine others |> bootstrap 11 10000 mean
    b >= 10 && 2 * a <= b && high < 0.0

let beats appeal mine others =
    let isSafer = safer mine others && appeal.Low > -0.25
    let isPreferred = appeal.Value >= 0.25 && appeal.Low > 0.0 && List.sum mine <= List.sum others
    match isPreferred, isSafer with
    | true, true -> "yes, more appealing and safer"
    | true, false -> "yes, more appealing"
    | false, true -> "yes, safer"
    | false, false when appeal.High < 0.25 -> "no"
    | _ -> "unclear"
