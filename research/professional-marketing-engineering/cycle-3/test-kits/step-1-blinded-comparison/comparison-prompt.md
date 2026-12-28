# The free AI comparison

Status: draft. Not for raters.

The comparison must be what a careful person could get for free. A weak comparison would make the method look good and teach us nothing.

## Rules for a fair comparison

- Use a general AI assistant that anyone can use for free. Choose it before the study, use the same one for everyone, and record its name, version and date.
- Start a new chat for each person. Turn off memory, and turn off use of the chat for training if the tool allows it.
- Paste only the locked fact sheet, with names and employers removed. Facts that may not be shared are already out. The developer must have agreed to this in the consent form.
- Use the prompt below word for word.
- Take the first answer. Then send the one follow-up. Do not pick the best of several tries.
- If the tool fails, start again once and write that down.
- Whoever runs this has not seen the method page.

## The prompt

```
You are helping a software developer write a one-page professional profile.

Use only the facts below. Do not add or guess numbers, job titles, tools, team
sizes or results. If a fact is marked "not supported", leave it out. If the person did part of something, say which part.

Write for someone hiring for the job described below. Include:
1. A headline of at most 12 words.
2. A summary of three or four sentences.
3. Five proof points, strongest first. Each says the problem, what the person did
   and the result, if the facts give one.
4. A list of skills that the facts support.

Use plain words. Avoid buzzwords. Use at most 350 words in total. Do not include
names, employers, schools or dates.

JOB:
[paste the five-line job description]

FACTS:
[paste the locked fact sheet]
```

## The one follow-up

```
Check your draft against this list and give me a corrected version only.
- Does every claim appear in the facts?
- Would a stranger know what this person does after ten seconds?
- Is the proof that best fits the job first?
- Does it say what this person did, not only what the team did?
- Is anything marked "not supported" still in it?
- Is it at most 350 words?
```

## Why the prompt is this strict

Telling an AI to use only given facts lowers made-up claims but does not end them. In one study, half the outputs still had problems with a strict prompt [L-05]. So both pages also get the same developer check and the same fact check. The follow-up list is the free checklist that the validation report asks for.
