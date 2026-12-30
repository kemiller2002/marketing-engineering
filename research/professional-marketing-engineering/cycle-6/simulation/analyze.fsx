/// Usage: dotnet fsi analyze.fsx <folder>. Reads ratings/1-9.csv, findings/1-2.csv, used/1-2.csv and quality/1-2.csv.
#load "../../cycle-4/simulations/Stats.fsx" "../../cycle-5/simulation/Contrast.fsx" "Design.fsx" "Decide.fsx"
open System
open System.IO
open Stats
open Contrast
open Decide
open Design

let folder = fsi.CommandLineArgs[1]
let rows kind n =
    File.ReadAllLines(Path.Combine(folder, kind, $"{n}.csv")) |> List.ofArray |> List.skip 1
    |> List.filter (String.IsNullOrWhiteSpace >> not) |> List.map (fun line -> line.Split ',' |> Array.map _.Trim())
let pageOf = List.allPairs people versions |> List.map (fun (p, v) -> label p v, (p, v)) |> Map.ofList
let personOf (cell: string) = int (cell.TrimStart 'D')

let scores = [ 1..9 ] |> List.collect (fun r -> rows "ratings" r |> List.map (fun c -> personOf c[0], r, Array.map float c[1..4]))
if scores.Length <> 360 then failwith $"expected 360 rows, found {scores.Length}"
let question i : Rating list = scores |> List.map (fun (p, r, s) -> { Person = p; Rater = r; Version = versionFor p r; Score = s[i] })
let findings = [ 1; 2 ] |> List.collect (rows "findings") |> List.map (fun c -> pageOf[c[0]], c[1], c[2])
let used = [ 1; 2 ] |> List.collect (rows "used") |> List.map (fun c -> pageOf[c[0]], float c[1], float c[2])
if used.Length <> 120 then failwith $"expected 120 checked pages, found {used.Length}"
let quality = [ 1; 2 ] |> List.collect (rows "quality") |> List.map (fun c -> personOf c[0], c[1]) |> Map.ofList

let count severity v p = findings |> List.filter (fun (key, s, _) -> key = (p, v) && s = severity) |> List.length
let serious v = people |> List.map (count "serious" v)
let show name (g: Gain) = printfn "  %-14s %.2f [%.2f, %.2f]" name g.Value g.Low g.High

for first, second in [ "merged", "free"; "merged", "prompt"; "prompt", "free" ] do
    printfn "%s against %s" first second
    let main = question 0 |> contrast first second
    show "would talk" main
    [ 1, "fits"; 2, "clear"; 3, "believable" ] |> List.iter (fun (i, name) -> question i |> contrast first second |> show name)
    for m in [ "A"; "B"; "C" ] do question 0 |> List.filter (fun x -> model x.Rater = m) |> contrast first second |> show $"model {m}"
    let difference = List.map2 (fun x y -> float (x - y)) (serious first) (serious second)
    let low, high = bootstrap 11 10000 mean difference
    printfn "  serious problems per person: %.2f [%.2f, %.2f]" (mean difference) low high
    for q in [ "good"; "average"; "messy" ] do
        let mine = main.PerPerson |> List.filter (fun (p, _) -> quality[p] = q) |> List.map snd
        printfn "  %s resumes: %.2f (%d people)" q (mean mine) mine.Length
    printfn "  beats it: %s" (beats { Value = main.Value; Low = main.Low; High = main.High } (serious first) (serious second))

for v in versions do
    let averages = [ 0..3 ] |> List.map (fun i -> question i |> List.filter (fun x -> x.Version = v) |> List.map _.Score |> mean |> sprintf "%.2f") |> String.concat " "
    let mine = used |> List.filter (fun ((_, version), _, _) -> version = v)
    let text p = File.ReadAllText(Path.Combine(folder, "pages", $"{label p v}.md"))
    let words = people |> List.map (fun p -> (text p).Split([| ' '; '\n' |], StringSplitOptions.RemoveEmptyEntries).Length |> float) |> mean
    let skills = people |> List.map (fun p -> (text p).Split("Skills:") |> Array.last |> _.Split(',') |> Array.length |> float) |> mean
    let leaked = findings |> List.filter (fun ((_, version), s, kind) -> version = v && s = "serious" && kind = "private") |> List.length
    printfn "%-7s scores %s | serious %d (private %d) on %d pages, minor %d | true items %.1f, confirmed %.1f | words %.0f, skills %.1f"
        v averages (List.sum (serious v)) leaked (serious v |> List.filter ((<) 0) |> List.length) (people |> List.sumBy (count "minor" v))
        (mine |> List.map (fun (_, a, _) -> a) |> mean) (mine |> List.map (fun (_, _, b) -> b) |> mean) words skills
