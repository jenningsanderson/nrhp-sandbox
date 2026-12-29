# NRHP Montana churn batch B — Missoula + singles (2026-12-28)

Scope from `conflation/montana-review-queue.json` Tier A/B unmatched refs checked
against every `models/montana/*/index.yaml`: **13 targets, all Tier B** —
Missoula 2 + single-county leftovers 11 (task estimated ~8 singles; actual 11).
Rosebud/Chouteau excluded (other batch). No push; site/manifest untouched;
coordinator handles publishing.

Overture: latest via STAC at run start, release **2026-12-16.0** (queue was
2026-11-18.0). Per-target NRHP point + 1 km envelopes (targets span counties);
envelope recorded per census entry. Candidate rejection/reassignment evidence in
county index `metadata.match.evidence` and `pipeline/manual-review/<ref>-REVIEW.md`.

Method: Section 7 read + nomination photos viewed for all 13 (Carlton/Modern
Hotel Photos PDFs not digitized — Text PDF photo pages used, labelled).
Bespoke `pipeline/manual/<ref>.py` per finished building, rooted in actual
Overture footprint, render-vs-photo x3. Critical judge = **same-agent second
pass, NOT independent** (depth 2/2, cannot spawn reviewer). Footprint-fit
<2.5/5 => held demote.

## Result: 11 finished, 2 held

Finished: Missoula 11000701 Carlton Community Church, 86000584 Camp Paxson
(main lodge only); Deer Lodge 00001522 Branscombe; Silver Bow 87002306 Madison
Grade School; Liberty 97000974 Chester Methodist; Park 79001415 Krohne Island;
Stillwater 91000422 Stoltz; Granite 86002787 Ringeling; Lake 82003173 Fort
Connah; Meagher 94000140 Wellman Block; Jefferson 11000951 Modern Hotel.

Held: Hill 94000865 Heltne Oil (merged 1682.6 m2 footprint, needs splitting,
fit 1/5); Custer 97000501 Ismay Jail (22.5 m2 jail absent from Overture/ML,
unmatched, fit 1/5). Held entries in county census, no model file, web=[].

Files: phase1.py/json, phase1b.py/json, write_census.py, finalize.py,
cache/ text/ pages/ in this dir; builder `pipeline/manual/_missoula_singles_builder.py`;
11 scripts `pipeline/manual/<ref>.py`; renders+reviews `pipeline/manual-review/<ref>-*`;
models `models/montana/<county>/models-by-gers/<GERS>.gltf`; county indexes updated
(missoula, deer_lodge, silver_bow, liberty, park, stillwater, granite, lake,
meagher, jefferson, hill, custer).
