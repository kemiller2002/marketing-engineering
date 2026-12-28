/// Builds blinded rating packets. Usage: dotnet fsi packets.fsx <folder with sheets, free and method>
#load "Stats.fsx"
open System
open System.IO

let folder = fsi.CommandLineArgs[1]
let read (parts: string list) = File.ReadAllText(Path.Combine(List.toArray (folder :: parts)))
let id person = $"D%02d{person}"
let after (mark: string) (text: string) = (text.Split(mark)[1]).Trim()
let before (mark: string) (text: string) = (text.Split(mark)[0]).Trim()
let job person = read [ "sheets"; $"{id person}.md" ] |> before "## Facts" |> after "## Job"
let page person version = read [ version; $"{id person}.md" ] |> fun text -> (text.Substring(text.IndexOf(char 10))).Trim()

let packet rater =
    [ 1..40 ]
    |> List.zip (Random(rater * 77) |> fun random -> List.init 40 (fun _ -> random.Next()))
    |> List.sortBy fst
    |> List.map (fun (_, p) -> $"## {id p}\n\n### Job\n{job p}\n\n### Profile\n{page p (Stats.version p rater)}\n")
    |> String.concat "\n---\n\n"

Directory.CreateDirectory(Path.Combine(folder, "packets")) |> ignore
[ 1..8 ] |> List.iter (fun r ->
    let dir = Path.Combine(folder, "packets", string r)
    Directory.CreateDirectory dir |> ignore
    File.WriteAllText(Path.Combine(dir, "packet.md"), packet r))
// For the fact checker: both pages of each person in a random, unlabeled order. The key stays outside its folder.
let coin person = Random(person * 31 + 5).Next(2) = 0
let versionOfX p = if coin p then "method" else "free"
let checker p =
    let first, second = if coin p then "method", "free" else "free", "method"
    let facts = read [ "sheets"; $"{id p}.md" ] |> after "## Facts"
    $"## {id p}\n\n### Facts\n{facts}\n\n### Page X\n{page p first}\n\n### Page Y\n{page p second}\n"
Directory.CreateDirectory(Path.Combine(folder, "check")) |> ignore
File.WriteAllText(Path.Combine(folder, "check", "pages.md"), [ 1..40 ] |> List.map checker |> String.concat "\n---\n\n")
File.WriteAllLines(Path.Combine(folder, "check-key.csv"), "person,x" :: List.map (fun p -> $"{id p},{versionOfX p}") [ 1..40 ])
printfn "packets written"
