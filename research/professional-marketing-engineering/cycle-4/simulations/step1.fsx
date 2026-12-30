/// Simulation 1. Usage: dotnet fsi step1.fsx <folder> <unsupported claims in method pages>
/// Reads ratings/N.csv with the header person,talk,fit,clear,believe.
#load "Stats.fsx"
open System
open System.IO
open Stats

let folder, unsupported = fsi.CommandLineArgs[1], int fsi.CommandLineArgs[2]
let models = Map [ "1", "A"; "2", "A"; "3", "A"; "4", "B"; "5", "B"; "6", "B"; "7", "C"; "8", "C" ]
let rows =
    [ for r in 1..8 do
        for line in File.ReadAllLines(Path.Combine(folder, "ratings", $"{r}.csv")) |> Array.skip 1 |> Array.filter (String.IsNullOrWhiteSpace >> not) do
            let cells = line.Split ','
            let number = int (cells[0].Trim().TrimStart 'D')
            string number, string r, version number r, Array.map float cells[1..4] ]
let question i = rows |> List.map (fun (p, r, v, s) -> { Person = p; Rater = r; Version = v; Score = s[i] })
let show name g = printfn "%-22s gain %.2f [%.2f, %.2f]" name g.Value g.Low g.High

if rows.Length <> 320 then failwith $"expected 320 ratings, found {rows.Length}"
let main = gain (question 0)
show "would talk" main
printfn "decision: %s" (decide unsupported main)
[ 1, "fits role"; 2, "clear"; 3, "believable" ] |> List.iter (fun (i, name) -> show name (gain (question i)))
for v in [ "method"; "free" ] do
    printfn "%s raw means: %s" v ([ 0..3 ] |> List.map (fun i -> question i |> List.filter (fun x -> x.Version = v) |> List.map _.Score |> mean |> sprintf "%.2f") |> String.concat " ")
for m in [ "A"; "B"; "C" ] do
    let xs = question 0 |> List.filter (fun x -> models[x.Rater] = m)
    let by v = xs |> List.filter (fun x -> x.Version = v) |> List.map _.Score
    // Remove each rater's average before comparing, because raters differ in strictness.
    let adjusted v = xs |> List.groupBy _.Rater |> List.map (fun (_, r) -> mean [ for x in r do if x.Version = v then x.Score ] - mean (List.map _.Score r)) |> mean
    printfn "model %s: method minus free %.2f points, spread %.2f" m (adjusted "method" - adjusted "free") (sd (by "method" @ by "free"))
let words v p = File.ReadAllText(Path.Combine(folder, v, $"D%02d{p}.md")).Split([| ' '; '\n' |], StringSplitOptions.RemoveEmptyEntries).Length |> float
let lengths v = [ 1..40 ] |> List.map (words v)
printfn "average words: method %.0f, free %.0f" (mean (lengths "method")) (mean (lengths "free"))
let extra = [ 1..40 ] |> List.map (fun p -> words "method" p - words "free" p)
let gains = let lookup = Map.ofList main.PerPerson in [ 1..40 ] |> List.map (fun p -> lookup[string p])
let correlation a b = List.map2 (fun x y -> (x - mean a) * (y - mean b)) a b |> List.sum |> fun s -> s / (39.0 * sd a * sd b)
printfn "extra length against gain: correlation %.2f" (correlation extra gains)
// How alike two raters are on the same page: between-page share of the variance.
let reliability =
    let cells = question 0 |> List.groupBy (fun x -> x.Person, x.Version) |> List.map (snd >> List.map _.Score)
    let between, within = 4.0 * (sd (List.map mean cells) ** 2.0), cells |> List.map (fun c -> sd c ** 2.0) |> mean
    (between - within) / (between + 3.0 * within)
printfn "agreement between single ratings: %.2f" reliability
// Added after the pages were written: each half was written by a different pair of writers.
[ "people 1 to 20", (fun p -> p <= 20); "people 21 to 40", (fun p -> p > 20) ]
|> List.iter (fun (name, keep) -> show name (question 0 |> List.filter (fun x -> keep (int x.Person)) |> gain))
