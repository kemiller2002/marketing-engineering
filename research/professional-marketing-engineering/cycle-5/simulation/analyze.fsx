/// Usage: dotnet fsi analyze.fsx <folder>. Reads ratings/1-9.csv, findings/1-2.csv and used/1-2.csv.
#load "../../cycle-4/simulations/Stats.fsx" "Design.fsx" "Contrast.fsx"
open System
open System.IO
open Stats
open Design
open Contrast

let folder = fsi.CommandLineArgs[1]
let rows (parts: string list) =
    File.ReadAllLines(Path.Combine(List.toArray (folder :: parts))) |> List.ofArray |> List.skip 1
    |> List.filter (String.IsNullOrWhiteSpace >> not) |> List.map (fun line -> line.Split ',' |> Array.map _.Trim())
let pageOf = List.allPairs people versions |> List.map (fun (p, v) -> label p v, (p, v)) |> Map.ofList

let scores =
    [ for r in 1..9 do for c in rows [ "ratings"; $"{r}.csv" ] -> int (c[0].TrimStart 'D'), r, Array.map float c[1..4] ]
if scores.Length <> 360 then failwith $"expected 360 rows, found {scores.Length}"
let question i = scores |> List.map (fun (p, r, s) -> { Person = p; Rater = r; Version = versionFor p r; Score = s[i] })

let findings = [ 1; 2 ] |> List.collect (fun n -> rows [ "findings"; $"{n}.csv" ])
let count v severity kind =
    findings |> List.filter (fun c -> snd pageOf[c[0]] = v && c[1] = severity && (kind = "" || c[2] = kind)) |> List.length
let serious v = count v "serious" ""
let used = [ 1; 2 ] |> List.collect (fun n -> rows [ "used"; $"{n}.csv" ]) |> List.map (fun c -> pageOf[c[0]], float c[1], float c[2])

let show name g = printfn "  %-14s %.2f [%.2f, %.2f]" name g.Value g.Low g.High
for other in [ "resume"; "questions" ] do
    printfn "evidence against %s" other
    let main = question 0 |> contrast "evidence" other
    show "would talk" main
    [ 1, "fits"; 2, "clear"; 3, "believable" ] |> List.iter (fun (i, n) -> question i |> contrast "evidence" other |> show n)
    printfn "  answer: %s" (decide main.Value main.Low main.High (serious "evidence") (serious other))
    for m in [ "A"; "B"; "C" ] do question 0 |> List.filter (fun x -> model x.Rater = m) |> contrast "evidence" other |> show $"model {m}"
printfn "questions against resume"
question 0 |> contrast "questions" "resume" |> show "would talk"
for v in versions do
    let averages = [ 0..3 ] |> List.map (fun i -> question i |> List.filter (fun x -> x.Version = v) |> List.map _.Score |> mean |> sprintf "%.2f") |> String.concat " "
    let mine = used |> List.filter (fun ((_, version), _, _) -> version = v)
    let words = people |> List.map (fun p -> File.ReadAllText(Path.Combine(folder, "pages", $"{label p v}.md")).Split([| ' '; '\n' |], StringSplitOptions.RemoveEmptyEntries).Length |> float) |> mean
    let affected = findings |> List.filter (fun c -> snd pageOf[c[0]] = v && c[1] = "serious") |> List.distinctBy (fun c -> c[0]) |> List.length
    printfn "%-10s scores %s | serious %d (false %d, private %d) on %d pages, minor %d | true items %.1f, with confirmed results %.1f | words %.0f"
        v averages (serious v) (count v "serious" "false") (count v "serious" "private") affected (count v "minor" "")
        (mine |> List.map (fun (_, a, _) -> a) |> mean) (mine |> List.map (fun (_, _, b) -> b) |> mean) words
let qualities = Directory.GetFiles(Path.Combine(folder, "quality")) |> Array.collect (File.ReadAllLines >> Array.skip 1) |> Array.map (fun l -> let c = l.Split ',' in int (c[0].TrimStart 'D'), c[1].Trim()) |> Map.ofArray
for other in [ "resume"; "questions" ] do
    let g = question 0 |> contrast "evidence" other
    for q in [ "good"; "average"; "messy" ] do
        let xs = g.PerPerson |> List.filter (fun (p, _) -> qualities[p] = q) |> List.map snd
        printfn "evidence against %s, %s resumes: %.2f (%d people)" other q (mean xs) xs.Length
// Two pairs of invented people are near twins, so repeat the main result without one of each pair.
for other in [ "resume"; "questions" ] do
    question 0 |> List.filter (fun x -> x.Person <> 22 && x.Person <> 34) |> contrast "evidence" other |> show $"38, {other}"
// Exploratory, decided after seeing the result: why did the evidence version score lower than free questions?
let flagged v = findings |> List.filter (fun c -> snd pageOf[c[0]] = v && c[1] = "serious") |> List.map (fun c -> fst pageOf[c[0]]) |> set
let wrong = flagged "questions"
question 0 |> List.filter (fun x -> not (wrong.Contains x.Person)) |> contrast "evidence" "questions" |> show $"{40 - wrong.Count} clean"
let text p v = File.ReadAllText(Path.Combine(folder, "pages", $"{label p v}.md"))
for v in versions do
    let skills p = (text p v).Split("Skills:") |> Array.last |> _.Split(',') |> Array.length |> float
    let firstPerson = people |> List.filter (fun p -> (text p v).Contains "I ") |> List.length
    let hedges p = [ "not measured"; "unknown"; "not checked"; "never measured"; "not known"; "estimate"; "no one"; "nobody"; "not confirmed"; "cannot" ] |> List.sumBy (fun h -> (text p v).Split(h).Length - 1) |> float
    printfn "%-10s skills listed %.1f, pages using I %d, words of doubt %.2f a page" v (people |> List.map skills |> mean) firstPerson (people |> List.map hedges |> mean)
