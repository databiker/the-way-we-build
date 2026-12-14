---
name: course-skill-graph
description: Use when mapping a course or curriculum as a prerequisite skill graph — visualizing which skills depend on which, surfacing the prerequisites a course assumes but never teaches, and turning those gaps into a pre-course readiness check that gives each student a personal prep list. Triggers on "build a skill graph / mastery graph", "prerequisite map", "what does my course assume", "readiness check", "prep path", or turning a syllabus into a dependency DAG. Course-agnostic; produces self-contained interactive HTML.
license: MIT
compatibility: Requires Node.js (for the graph validation snippet) and a browser to view the output. No other dependencies.
metadata:
  author: mprokopov
  version: "1.0"
---

# Build a course skill graph

## Overview

A **skill graph** is a prerequisite DAG of a course: nodes are skills, edges mean "needs before". Its payoff is not re-drawing the syllabus — it is **surfacing the prerequisites the course assumes but never teaches**. Those are where students silently stall: a missing foundation never announces itself, it just looks like "didn't get week 3".

This skill produces two linked artifacts, both self-contained HTML (no build step, no server, no dependencies):

1. **The skill graph** — the instructor-facing map. Which skills sit on which; where the gaps are.
2. **The readiness check** — the student-facing companion. One short probe per gap; the misses become that student's personal prep list, before the course starts.

**Core principle:** every node comes from the course's *real* content and *real* assessments. A graph populated from guesses looks authoritative and teaches the wrong thing.

## When to use

- Turning a syllabus / module list / learning objectives into a dependency map.
- Designing pre-course prep ("what should a student know before Day 1").
- Auditing where a course assumes a skill it never covers.
- Prep for a talk, course review, or handover.

**When NOT to use:** a linear reading list with no real prerequisites; a single lesson (too small to have a graph).

## The three node kinds — the middle one is the point

| kind | meaning | color |
|---|---|---|
| `prereq` | **assumed prerequisite, NEVER taught** — the discovery payload | red |
| `tutorial` | taught (lecture / tutorial / reading), not graded standalone | blue |
| `challenge` | taught **and** assessed (graded lab / exam / project) | green |

If your graph has no red nodes, you have not done the job. Every course assumes something.

## Method

### 1. Gather ground truth — never trust a summary

Read the course's actual artifacts, not a description of them:

- module/unit list and ordering (the real spine — often NOT the "obvious" one);
- per-module content items (tutorials, labs, projects, readings);
- learning objectives, if any;
- **the assessments themselves** — exam questions, lab acceptance checks, rubric lines, debug tasks. These are the source of truth for each node's `diag` and `fails`. (On platforms with automated lab checks, those checks *are* the de-facto rubric — students iterate against them.)

> If a source (a note, a colleague, a blog post) asserts the course's shape, **verify it against the syllabus and reconcile the difference explicitly.** Assumed topologies are frequently wrong — extra topics that aren't taught, wrong ordering, omitted strands.

### 2. Taught nodes

One node per real content item. Kind = `challenge` if graded/assessed, else `tutorial`. Set `week` to its module/stage; `unit`/`co` to its location tag and objective.

### 3. Untaught prerequisites — the payload

For each early node, ask: *what does this silently require that the course never teaches?* Make each a `prereq` node with `week:"pre"` and `reqs:[]`.

**Ask the instructor, don't guess.** The gaps that matter are the ones students actually stall on, and the person teaching it knows. A plausible-sounding gap list assembled from general knowledge will contain wrong entries — skills students handle fine, or skills the course actually does teach. Two failure modes to check by name:

- **Not a real stall point.** It looks foundational but nobody struggles with it. Drop it.
- **Actually taught.** If a module covers it, it's a blue node, not a gap. Miscolouring this inflates the finding and undermines the whole map.

Prefer the gap *underneath* the symptom. "Students struggle with SSH keys" usually means the real missing pieces are **basic cryptography** (what a key pair even is) and **OS fundamentals** — the tool is where it surfaces, not what's missing.

**If no instructor is available** (working from a syllabus alone), don't stall — produce the red list as an explicit *draft for review*:

- ground every red node in either a verbatim syllabus line or a named module's stated content;
- **mark the inferred ones** and say what would flip each to blue ("if M3 already explains what a signature is, this is taught");
- hand the list back with a "confirm before sending the check to students" note.

A flagged draft is useful. An unflagged guess presented as a finding is the failure mode.

### 4. Edges

Set each node's `reqs` to its direct prerequisites. Keep it acyclic. Cross-cutting foundations (one skill feeding four taught nodes) are what make gaps visible — draw those edges.

### 5. Populate node fields — grounded, and by kind

- **`diag` depends on kind.** For `tutorial`/`challenge` nodes, lift it from a real assessment (exam question, lab check, rubric line); a tutorial never assessed standalone may leave it blank. For `prereq` nodes there is no course assessment by definition — write a **readiness probe**: a small check a student could self-run. Those become the readiness check in step 7, so prereqs *should* carry a `diag`.
- **`fails`** = failure modes from real grading/debug data. Without that data, derive them from the **semantics of the acceptance check** — how a submission can technically pass while being wrong. "Students make mistakes" is not grounded. For a node with **no acceptance check at all** (an ungraded tutorial), neither source exists: use the downstream graded item that is the only thing ever verifying it, and say so. If nothing downstream verifies it either, that is itself the finding — write the *structural* fact ("a student can skip this module entirely and still finish at full marks") rather than inventing student mistakes.
- **`fails` for a `prereq` node** is different again: there is no assessment and no grading data,
  so write **the misconception a student actually holds** ("thinks the key pair is one secret to
  guard"), or the structural consequence of lacking it ("cannot submit anything from week 1"). Not
  generic slips like "tabs vs spaces" — those are typos, not gaps, and they make the map look
  authoritative while saying nothing.
- **`res`** = resource slugs / paths / links.

**Marking an inferred red node.** When you inferred a gap rather than reading it in the syllabus
(see step 3), say so in the node itself, not only in your chat reply — the file outlives the
conversation. Suffix `unit` with `INFERRED — confirm`, and make the first `fails` entry state what
would flip it ("NOT confirmed: if session 3 teaches this from scratch, it is a taught node"). The
teacher then sees the flag in the detail panel while reviewing.

### 6. Emit + validate the graph

1. Copy `skill-graph-template.html` to your target path.
2. Replace `{{COURSE_NAME}}` and `{{COURSE_SUBTITLE}}`.
3. Replace the `NODES` array (schema is documented in the template's comment).
4. Keep **one `data-week` toolbar button per distinct `week` value**; add/delete to match.
5. Validate — dangling refs, duplicate ids, and cycles are the failure modes:

Pass your filename as the first argument (don't hardcode it):

```bash
node -e '
const f=process.argv[1]; const html=require("fs").readFileSync(f,"utf8");
const NODES=eval(html.match(/const NODES = (\[[\s\S]*?\n\]);/)[1]);
const ids=new Set(NODES.map(n=>n.id)); let ok=true;
NODES.forEach(n=>n.reqs.forEach(r=>{if(!ids.has(r)){console.error("BAD req",n.id,"->",r);ok=false;}}));
const seen=new Set(); NODES.forEach(n=>{if(seen.has(n.id)){console.error("DUP",n.id);ok=false;}seen.add(n.id);});
const child={}; NODES.forEach(n=>n.reqs.forEach(r=>(child[r]=child[r]||[]).push(n.id)));
const color={}; (function(){function d(id){color[id]=1;for(const c of(child[id]||[])){if(color[c]===1){console.error("CYCLE",id,"->",c);ok=false;}else if(!color[c])d(c);}color[id]=2;}NODES.forEach(n=>{if(!color[n.id])d(n.id);})})();
NODES.filter(n=>n.kind==="prereq"&&!n.diag).forEach(n=>console.error("PREREQ MISSING diag (needed for the readiness probe):",n.id));
if(!NODES.some(n=>n.kind==="prereq"))console.error("WARN no prereq nodes — every course assumes something; step 3 was skipped?");
const weeks=[...new Set(NODES.map(n=>String(n.week)))].sort();
const btns=[...html.matchAll(/data-week="([^"]+)"/g)].map(m=>m[1]).sort();
weeks.filter(w=>!btns.includes(w)).forEach(w=>console.error("WARN week with no toolbar button:",w));
const direct={}; NODES.forEach(n=>n.reqs.forEach(r=>direct[r]=(direct[r]||0)+1));
function desc(id,acc=new Set()){(child[id]||[]).forEach(c=>{if(!acc.has(c)){acc.add(c);desc(c,acc);}});return acc;}
console.log("nodes",NODES.length,"edges",NODES.reduce((s,n)=>s+n.reqs.length,0),
  "| kinds",JSON.stringify(NODES.reduce((a,n)=>((a[n.kind]=(a[n.kind]||0)+1),a),{})),ok?"VALID":"INVALID");
console.log("\nPREREQ fan-out ranking (probe order for the readiness check):");
NODES.filter(n=>n.kind==="prereq")
 .map(n=>({id:n.id,d:direct[n.id]||0,t:desc(n.id).size}))
 .sort((a,b)=>b.d-a.d||b.t-a.t)
 .forEach((x,i)=>console.log(`  ${i+1}. ${x.id.padEnd(14)} ${x.d} direct / ${x.t} transitive`));' \
  skill-graph.html
```

**"Fan-out" means direct dependents, tie-broken by transitive dependents.** Both are printed
because they can disagree: a node with 2 direct children that each fan out widely may matter more
than one with 3 leaf children. When they disagree sharply, prefer transitive — it answers "how much
of the course is unreachable without this?"

Layout is automatic — a node's column is its longest prerequisite path. Never position nodes by hand; only edit `NODES`. Open it in a browser and confirm the **⚠ Untaught prereqs only** toggle isolates the red nodes.

### 7. Build the readiness check

Turn each red node into one probe using `readiness-check-template.html`: replace `{{COURSE_NAME}}` and the `PROBES` array, keeping each probe's `id` identical to its graph node id so the two stay in sync.

What makes a probe work:

- **A concrete situation with a right answer**, not "do you know X?". Self-rated confidence is worthless; failing to answer a specific question is informative. Prefer "here is a real error / real output — what does it mean, or what would you check?"
- **Order by fan-out** — the gap feeding the most downstream nodes goes first (the validator prints the ranking).
- **Frame it as a head start, not a placement test.** No scoring, no storage, nothing sent anywhere. The output is a prep list, not a verdict.
- 4–8 probes, ~60 seconds total.

### 8. Read the structure back

The shape is itself a finding — say it out loud:

- The **deepest node** is the most integrative (usually the capstone/exam).
- The **highest fan-out `prereq`** is the biggest silent-gap risk and the first thing prep should cover.
- A red node with edges into week 1 means the course is unreachable without an untaught skill.

## Common mistakes

| Mistake | Fix |
|---|---|
| Guessing the gaps instead of asking the instructor | The teacher knows where students stall. Confirm the red list with them (step 3). |
| Marking a taught skill as a gap | If a module covers it, it's blue. Check the syllabus before colouring it red. |
| Naming the tool instead of the missing foundation | "SSH keys" → the gap is cryptography + OS fundamentals. Go one layer down. |
| Trusting a source's assumed topology | Verify against the real syllabus; reconcile explicitly (step 1). |
| No `prereq` nodes at all | You skipped the payload. Every course assumes something. |
| Invented, generic `diag`/`fails` | Taught nodes: lift from real assessments. Prereqs: a self-run probe. `fails`: from grading data, else the acceptance check's false-green. |
| Probes that ask "are you comfortable with X?" | Ask a concrete question with a right answer instead. |
| Hand-placing nodes / editing layout math | Don't. Depth layout is automatic; only edit `NODES`. |
| Missing `data-week` button | One per distinct `week` value, or that stage can't be filtered. |
| Cycle or dangling `reqs` | Run the validator (step 6). |

## Files

- `skill-graph-template.html` — instructor-facing map. Edit `NODES`, the two `{{...}}` placeholders, the `data-week` buttons.
- `readiness-check-template.html` — student-facing check. Edit `PROBES` and `{{COURSE_NAME}}`.
- `README.md` — how another teacher installs and runs this.

Both templates are standalone HTML: open locally, attach to an LMS, or host on any static host.

## Related

Prior art worth knowing: [Marble's curriculum graph](https://withmarble.com/curriculum/) maps prerequisites for school subjects ("every link says what must come first, and why") but deliberately stops at transparency — it doesn't diagnose an individual learner. Step 7 is the move past that: put a specific student on the map and hand them their own list.
