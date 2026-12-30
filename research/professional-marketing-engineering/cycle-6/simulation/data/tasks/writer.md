# Task
Each input file has a job and facts. For each file separately, as if in a fresh chat, follow this prompt word for word, then apply the follow-up once to your own draft and save only the corrected version.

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

# Page format
```
# Pnnn
**Headline**

Summary paragraph.

- up to five proof points

Skills: comma separated
```
Same four parts and nothing else. At most 350 words. No names of people, employers, schools, no dates. No em dashes. Do not name any method, prompt or process.
