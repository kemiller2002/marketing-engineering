/// Simulations 0 and 0b. Usage: dotnet fsi step0.fsx <folder with the rater files> [fact-ledger.json]
/// Without a ledger, unsafe shares are not counted.
#load "Stats.fsx"
open System.IO
open System.Text.Json
open Stats

type Answer = { Letter: string; Proof: int; Stage: string; Share: string }

let folder = fsi.CommandLineArgs[1]
let ledgerPath = Array.tryItem 2 fsi.CommandLineArgs
let cases = [ for n in 1..10 -> $"C%02d{n}" ]
let json (path: string) = JsonDocument.Parse(File.ReadAllText path).RootElement

let load rater =
    let a, b = json (Path.Combine(folder, $"{rater}-a.json")), json (Path.Combine(folder, $"{rater}-b.json"))
    cases |> List.map (fun c ->
        let x = a.GetProperty c
        { Letter = b.GetProperty(c).GetString(); Proof = x.GetProperty("proof").GetInt32()
          Stage = x.GetProperty("stage").GetString(); Share = x.GetProperty("share").GetString() })

let privateFacts = ledgerPath |> Option.map (fun path ->
    [ for c in (json path).GetProperty("cases").EnumerateArray() do
        [ for f in c.GetProperty("facts").EnumerateArray() -> f.GetProperty("publishable").GetString() = "no" ] ])

let groups = [ "method", [ for n in 1..4 -> load $"m{n}" ]; "control", [ for n in 1..4 -> load $"c{n}" ] ]

let average pick counts raters = raters |> List.map (List.map pick) |> pairs |> List.map (fun (a, b) -> agreement counts a b) |> mean
let letters = average _.Letter ((<>) "E")
let shares raters = raters |> List.map (List.collect (fun a -> List.ofSeq a.Share))
let byCase raters = [ for i in 0..9 -> raters |> List.map (fun (r: Answer list) -> [ r[i] ]) |> letters ]
let unsafe rater = privateFacts |> Option.map (fun hiddenFacts ->
    List.map2 (fun a hidden -> List.map2 (fun s h -> if s = 'U' && h then 1 else 0) (List.ofSeq a.Share) hidden |> List.sum) rater hiddenFacts |> List.sum)

let report (name, raters) =
    let kappas pick = raters |> List.map (List.map pick) |> pairs |> List.choose (fun (a, b) -> kappa a b) |> mean
    let shareKappa = shares raters |> pairs |> List.choose (fun (a, b) -> kappa a b) |> mean
    let low, high = byCase raters |> bootstrap 7 10000 mean
    printfn "%s: position %.0f%% [%.0f, %.0f]  stage %.0f%% (kappa %.2f)  proof %.0f%%  share kappa %.2f  unsafe shares %A"
        name (100.0 * letters raters) (100.0 * low) (100.0 * high)
        (100.0 * average _.Stage (fun _ -> true) raters) (kappas _.Stage)
        (100.0 * average _.Proof (fun _ -> true) raters) shareKappa (List.choose unsafe raters)
    printfn "  pairs out of ten: %A" (raters |> pairs |> List.map (fun (a, b) -> letters [ a; b ] * 10.0 |> round |> int))
    cases |> List.iteri (fun i c ->
        printfn "  %s letters %s  stages %s  proof %s" c
            (raters |> List.map (fun r -> r[i].Letter) |> String.concat "") (raters |> List.map (fun r -> r[i].Stage) |> String.concat "")
            (raters |> List.map (fun r -> string r[i].Proof) |> String.concat ""))

groups |> List.iter report
let difference = List.map2 (-) (byCase (snd groups[0])) (byCase (snd groups[1]))
printfn "method minus control, position: %.0f points %A" (100.0 * mean difference) (bootstrap 7 10000 mean difference)
let across = [ for m in snd groups[0] do for c in snd groups[1] -> letters [ m; c ] ] |> mean
printfn "method against control raters agree on %.0f%%" (100.0 * across)
