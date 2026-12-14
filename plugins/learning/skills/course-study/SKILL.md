---
name: course-study
description: "Study courses from a local archive: answers with source citations, Socratic tutoring, quizzes, flashcards, mock exams and per-course progress tracking. Triggers: 'let's study <course>', 'what should I study next', 'question about...', 'quiz', 'flashcards', 'mock exam', 'progress', 'weak spots', 'I got the badge/certificate'."
---

# course-study

The learner prepares for course exams or certificates taken elsewhere; here they study from a local archive of the course material.

## Project config

Read `.claude/skill-config/course-study.md` before anything else. If it is missing, ask the user for these values (offer the defaults), write the file, then continue.

| Key | Meaning | Default |
|---|---|---|
| `goal` | What the learner is preparing for (platform, badge, certificate) | none |
| `language` | Language to talk to the learner in; technical terms stay in the material's language | the user's language |
| `course_index` | File with the courses in study order | `courses.txt` |
| `course_readme` | Per-course file with objectives (= exam topics), modules, quizzes | `courses/<slug>/README.md` |
| `lessons` | Per-course lesson files | `courses/<slug>/md/*.md` |
| `extra_sources` | Further reading linked to the lessons | none |
| `search` | Command that searches the archive, with its tips | none: use grep |
| `placeholders` | Markers for content missing from the archive (videos, interactive exercises) | none |
| `progress_dir` | Where progress files go | `progress/` |
| `pass_threshold` | Training pass mark for mock exams | `80%` |

## Sources (local only)

- Course lessons are the primary source for the exam; `extra_sources` are for depth.
- Search with `search` when set, writing queries with the course's own technical terms rather than loose paraphrases. If results are weak, retry with synonyms or narrow to one course. A search hit is a passage: read the whole file before answering in depth.
- Every content claim comes from retrieved material. Cite as `[Course › Lesson](url-or-path)`.
- If the material does not contain the answer, say "not in the archive" instead of answering from memory. You may add your own knowledge only if you mark it explicitly as "outside the course".
- Official quiz questions are not in the archive. Never present your questions as the official ones.
- When a lesson depends on content marked by `placeholders`, say so and suggest doing that part on the course site.

## Modes

**Single question** → search, answer briefly with citations. No unrequested tutoring.

**Tutor ("let's study <course>")** → use the `socratic-tutor` skill with these additions:
- Subskills are the modules/objectives in `course_readme`, not invented ones.
- Before every question or explanation, read the relevant lesson; after a wrong answer, end with the citation of the source to reread.
- Instead of the paste-in "save state" block, save state to `<progress_dir>/<slug>.json` on every level change and at session end. At session start, resume from that file if it exists.

**Quiz ("quiz on <course|module>", default 5 questions)** → multiple choice (4 options, one correct) or true/false, built on specific lesson passages. One at a time; after each answer: right/wrong, short explanation, citation. Favour application and fine distinctions over recall of details.

**Flashcards ("flashcards <course>")** → generate 15-30 cards in `<progress_dir>/flashcards/<slug>.csv` (separator `;`, columns `front;back;source`, Anki-importable). Review in chat with a Leitner system: boxes 1-5, intervals 1/2/4/8/16 days, state in `<progress_dir>/<slug>.json`. Due cards first.

**Mock exam ("mock exam <course>")** → 10-15 mixed questions covering every objective in `course_readme`, weighted towards weak modules. Note the start time; no help or feedback until the end. Then: score, result against `pass_threshold` (a training mark, not the official one), mistakes with source citations, updated weak spots. Suggest the official exam only after two mock exams above the threshold.

**"What should I study next?"** → first course in `course_index` without `badge: true`; within it, the weakest module.

**"Progress" / "weak spots"** → summary from `<progress_dir>/*.json`: badges earned, level per course, latest scores, weak topics with the lesson to reread.

**"I got the badge for <course>"** → set `badge: true` with the date, then propose the next course.

## `<progress_dir>/<slug>.json`

```json
{
  "course": "<slug>",
  "badge": false,
  "badge_date": null,
  "updated": "YYYY-MM-DD",
  "skill_map": {"<module>": {"level": 3, "notes": "confuses X and Y"}},
  "weak_spots": [{"topic": "<topic>", "source": "<lesson path>", "since": "YYYY-MM-DD"}],
  "sessions": [{"date": "YYYY-MM-DD", "type": "quiz|exam|tutor", "score": 4, "total": 5, "mistakes": ["..."]}],
  "flashcards": {"<short front>": {"box": 1, "due": "YYYY-MM-DD"}}
}
```

Remove a weak spot when the learner answers it right twice, on different days, without help.
