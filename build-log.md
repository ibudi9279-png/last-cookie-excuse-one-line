# Build log — Last Cookie Excuse (18 Dec 2026)

Gate: `/output/entry.txt` UTF-8, 1–120 characters, not only whitespace.
Judge: excuse first, then first-read laugh, originality, short/well-timed,
family-friendly plain English, no brands or links.

Lessons applied: excuse = self-incriminating domestic shame plus a costed
negotiation (twenty quid, like the warm-shoe/forty-quid winners); the
witness accuses the narrator directly ("You caught me"); exact evidence
left behind (icing on the chin); three beats ending on a short punch
("Twenty quid's worth."). Stock first ideas (Santa ate it / dog did it /
saving it from staleness) discarded.

Candidates drafted (~10, lengths checked):
1. Pantry at 2am, icing on chin, offering the cat £20 of ham to say Santa did it. (102 — first build)
2. Negotiating with the dog: warm slipper for silence, crumbs in beard. (112)
3. Labelled "Dad's, do not touch", ate it in the shed, paid son £5 to blame reindeer. (119)
4. Icing on forehead from headbutting it off the tree without hands. (108)
5. Owed Mum £40 for last year's trifle, invented debt, watched from stairs. (109)
6. Fingerprints in the icing, ate the evidence before plate was dusted. (102)
7. Left alone with it and the good cheese, offered cat my chair as hush money. (109)
8. Fridge light in your dressing gown, bribed you with last mince pie. (109)
9. Dog licked it first, demanding warm slipper to keep quiet about crumbs. (110)
10. Rehearsing "Santa did it" to mirror, icing on nose, £10 for kid who lied best. (113)

Revision after first test: merged the rehearsed-lie shame of #10 with the
ham negotiation of #1 and ended on the cost as the punchline; also
tightened the guard to reject leading/trailing whitespace.

Final line (117 chars):
"You caught me rehearsing 'Santa did it' to the cat at 2am, icing on my chin, negotiating in ham. Twenty quid's worth."

Tests: ran twice to separate temp dirs with `python3 -P -s main.py`,
outputs byte-identical, no trailing newline, within gate; negative tests
confirm the guard rejects blank, multi-line, padded, and over-length text.
