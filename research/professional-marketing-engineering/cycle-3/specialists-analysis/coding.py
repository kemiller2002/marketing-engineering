"""Pure helpers that turn survey answers into breadth measures and shared controls."""
from collections import Counter

import numpy as np
import pandas as pd

NOT_GENERAL_PURPOSE = frozenset({
    "HTML/CSS", "SQL", "Bash/Shell", "Bash/Shell (all shells)", "PowerShell", "VBA", "Node.js", "Other, please specify"})

FAMILIES = {
    "javascript": "JavaScript;TypeScript;HTML/CSS;Node.js;React;React.js;Angular;Angular.js;AngularJS;Vue.js;Express;"
                  "jQuery;Next.js;Nuxt.js;NestJS;Svelte;SvelteKit;Gatsby;Fastify;Deno;Remix;Solid.js;SolidJS;Astro;"
                  "Preact;Koa;Hono;Qwik;Lit;Htmx;htmx;Strapi",
    "dotnet": "C#;F#;Visual Basic (.Net);VBA;ASP.NET;ASP.NET Core;ASP.NET CORE;Blazor;PowerShell",
    "jvm": "Java;Kotlin;Scala;Groovy;Clojure;Spring;Spring Boot;Play Framework",
    "python-data": "Python;R;MATLAB;Matlab;Julia;SAS;Flask;Django;FastAPI;Mojo",
    "systems": "C;C++;Rust;Assembly;Zig;Fortran;Ada;Zephyr;MicroPython;Nim;Axum",
    "php": "PHP;Laravel;Symfony;Drupal;WordPress;CodeIgniter;Yii 2",
    "ruby": "Ruby;Crystal;Ruby on Rails",
    "mobile": "Swift;Objective-C;Dart",
    "go": "Go",
    "functional": "Haskell;Elixir;Erlang;OCaml;Elm;Phoenix;Gleam;LISP;Lisp;Prolog",
}
FAMILY_OF = {tool: family for family, tools in FAMILIES.items() for tool in tools.split(";")}

EXPERIENCE_WORDS = {"Less than 1 year": 0.5, "More than 50 years": 51}
BANDS = {"under 5": (0, 5), "5 to 9": (5, 10), "10 to 19": (10, 20), "20 or more": (20, 99)}


def options(answer):
    """Split one semicolon-separated answer into a tuple of options."""
    return tuple(o.strip() for o in answer.split(";") if o.strip()) if isinstance(answer, str) else ()


def general_languages(answer):
    return tuple(o for o in options(answer) if o not in NOT_GENERAL_PURPOSE)


def effective_families(tools):
    """1 / Herfindahl index of the families the tools belong to. One family gives 1; missing if none is mapped."""
    counts = Counter(FAMILY_OF[t] for t in tools if t in FAMILY_OF).values()
    return sum(counts) ** 2 / sum(n * n for n in counts) if counts else np.nan


def years(answer):
    return pd.to_numeric(answer.replace(EXPERIENCE_WORDS), errors="coerce")


def year_bins(numeric):
    edges = [-1, 0.9, 1.9, 2.9, 3.9, 4.9, 6.9, 9.9, 12.9, 15.9, 19.9, 24.9, 29.9, 99]
    return pd.cut(numeric, edges).astype(str)


def pool_small(series, minimum=50, other="(small)"):
    counts = series.map(series.value_counts())
    return series.where(counts >= minimum, other)


def zscore(series):
    return (series - series.mean()) / series.std()


def language_group(count):
    return pd.cut(count, [0, 1, 3, 5, 99], labels=["1", "2 to 3", "4 to 5", "6 or more"]).astype(str)
