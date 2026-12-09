# Notes for whoever edits this site

## Counts on the screens (read this before adding questions)
Every question count the site shows (home card, term card, unit card, video page card)
comes from **savant-counts.js**, which is generated from the question data. Nothing is
typed by hand any more.

If you add, remove or move questions, regenerate the file and run the check:

    node build/check-counts.mjs --regen   # rewrite savant-counts.js from the data
    node build/check-counts.mjs           # exit 0 = counts match the data, exit 1 = drift

The check signs in as a student and re-counts every unit through the same
`rpc/unit_questions` call the app uses. If it exits non-zero, do not publish.

## A lesson is not an entity
Lessons exist only as title strings inside the unit question data. There is no lesson
id, no lesson screen, and no questions bound to a lesson. Making a lesson real needs:
an id per lesson, a screen for it, questions tagged with that lesson, and a progress
row per lesson. That is a product decision, not a fix.

## Build check is manual
There is no CI. The publish step is: run `node build/check-counts.mjs`, then push.
