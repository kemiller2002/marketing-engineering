/// Who writes, rates and checks what. Pure functions only.
module Design

let people = [ 1..40 ]
let versions = [ "resume"; "questions"; "evidence" ]
let id person = $"D%02d{person}"
let indexOf version = List.findIndex ((=) version) versions

/// Four writers. No writer gets the same person twice.
let writer person version = 1 + (person + indexOf version + (person - 1) / 4) % 4

/// Nine raters. Each sees each person once, and each page gets three raters.
let versionFor person rater = versions[(person + rater + (person - 1) / 3) % 3]

/// Three AI models with three raters each. Every model sees every page once.
let model rater = [ "A"; "B"; "C" ][(rater - 1) / 3]

/// A page label that says nothing about the version.
let label person version = $"P%03d{100 + ((3 * (person - 1) + indexOf version) * 47 + 13) % 121}"
