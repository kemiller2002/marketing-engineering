/// Prepares unlabeled files. Usage: dotnet fsi prepare.fsx <folder> writers|raters|checkers
#load "../../cycle-4/simulations/Stats.fsx" "Design.fsx"
open System
open System.IO
open Design

let folder, stage = fsi.CommandLineArgs[1], fsi.CommandLineArgs[2]
let read (parts: string list) = File.ReadAllText(Path.Combine(List.toArray (folder :: parts))).Trim()
let write (parts: string list) (text: string) =
    let path = Path.Combine(List.toArray (folder :: parts))
    Directory.CreateDirectory(Path.GetDirectoryName path) |> ignore
    File.WriteAllText(path, text + "\n")
let file person = $"{id person}.md"
let job person = ((read [ "truth"; file person ]).Split("## Background")[0]).Split("## Job wanted")[1] |> _.Trim()
let withoutTitle (text: string) = if text.StartsWith "# " then text.Substring(text.IndexOf(char 10)).Trim() else text
let shuffle seed items =
    let random = Random(seed: int)
    items |> List.map (fun x -> random.Next(), x) |> List.sortBy fst |> List.map snd

/// The two versions without an evidence file carry the raw material, as a real user would paste it.
let facts person version =
    let resume = withoutTitle (read [ "resume"; file person ])
    match version with
    | "resume" -> resume
    | "questions" -> resume + "\n\nMore about my work, in answer to questions:\n\n" + withoutTitle (read [ "answers1"; file person ])
    | _ -> withoutTitle (read [ "evidence"; file person ])

let pages = List.allPairs people versions
let page (person, version) = withoutTitle (read [ "pages"; $"{label person version}.md" ])

match stage with
| "writers" ->
    pages |> List.iter (fun (p, v) ->
        write [ "writers"; string (writer p v); $"{label p v}.md" ] $"# {label p v}\n\nJOB:\n{job p}\n\nFACTS:\n{facts p v}")
| "raters" ->
    [ 1..9 ] |> List.iter (fun r ->
        people |> shuffle (r * 101)
        |> List.map (fun p -> $"## {id p}\n\n### Job\n{job p}\n\n### Profile\n{page (p, versionFor p r)}")
        |> String.concat "\n\n---\n\n"
        |> write [ "raters"; string r; "packet.md" ])
| _ ->
    let entry p =
        let shown = versions |> shuffle (p * 13) |> List.map (fun v -> $"### Page {label p v}\n{page (p, v)}") |> String.concat "\n\n"
        let truth = withoutTitle (read [ "truth"; file p ])
        $"# {id p}\n\n{truth}\n\n{shown}"
    [ 1, [ 1..20 ]; 2, [ 21..40 ] ]
    |> List.iter (fun (n, group) -> group |> List.map entry |> String.concat "\n\n---\n\n" |> write [ "checkers"; string n; "pages.md" ])
printfn "%s files ready" stage
