# Oregon held audit prep — 2026-12-28 (no Oregon edits)

Prep only: no Oregon index/model/manifest changes made. Counts from a fast
line parse (grep-style, entry-level fields only) of
`models/oregon/*/index.yaml` (36 county files; parse script preserved at
`conflation/tierc-t5/oregon_audit_parse.py`). Entry-level `status` /
`heldReason` / `nrhpRefs` / `heldRefs` / `modelFile` only — nested
`metadata.heldReason` copies ignored, per INDEX_SCHEMA (entry level wins).
Reason categories are keyword classes over the entry-level `heldReason`
text, first-match in the order: demolished, duplicate/shared, missing,
fragment, orientation, merged/oversize, wrong/contradicted, complex,
address/name, rematch-unspecified, other. Keyword classes are a triage
aid, not a re-judgement of any entry; spot-check before acting on a row.

## Totals

- Entries: 1,410 = 1,145 finished + 265 held + 0 queued.
- All 265 held entries have a model file on disk (held = sculpted but not
  publishable as sited); 0 are `unmatched-<ref>` census entries.
- 3 finished entries also carry held shared refs (`heldRefs`):
  Multnomah 79002142, Union 79002149, Wasco 82003754.
- 197/265 held reasons explicitly say rematch / split / redraw.
- 20/265 say the model was already sculpted on one lobe/portion only
  ("modelled … lobe only" / "modelled on footprint") — these are the
  cheapest re-checks: the form work exists, only the footprint root is
  in question.

## Held by reason category

| Category | n | Share | Sample heldReasons (verbatim, truncated) |
|---|---:|---:|---|
| Merged / oversize footprint | 196 | 74% | Baker 91000166 "footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged"; Benton 08000254 "solid 37x51m rectangle fills H-plan courts between end wings"; Clackamas 022572d4/82003722 "merges church with parsonage/other south block (661m2 vs ~170m2 church); modelled church only in north lobe" |
| Fragment / partial (too small) | 39 | 15% | Clackamas 13000118 "509m2 is only a fragment of 64,000sqft clubhouse"; Coos 79002050 "footprint-fragment: 27m2/4.6x7.3m vs domed church"; Jackson 78002292 "217m2 vs nomination 47x140ft (611m2) four-story block; fragment only" |
| Rematch/split, unspecified geometry | 10 | 4% | Marion 11000078 "3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split"; Lane 02001486 "97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource" |
| Other | 6 | 2% | Multnomah 100008329 "Nomination not digitized; substitute sources insufficient"; Washington 100007088 "substitute source not cached/retrieved and no photo PDF; footprint … sprawl vs 1.5st clubhouse form unverifiable"; Douglas 97000589 "footprint 499m2 truncated vs 80x90ft 669m2" |
| Complex / district multi-building | 4 | 2% | Clackamas 86000842 "District of 21 buildings/19 contributing; single footprint identity unestablished"; Deschutes 82003724 "Group of 3 contributing buildings on one 103m2 footprint … needs split/rematch" |
| Wrong / contradicted footprint | 4 | 2% | Jackson 80003318 "only 45m2 7x7m vs nomination 36x32ft house plus west bay; partial/wrong footprint"; Lane 86001224 "46x55m/2219m2 uniform volume contradicts Sec7 53ft front stepping to 15ft at court/cloister wings" |
| Duplicate / shared claim | 3 | 1% | Klamath 88002625 "footprint-merged-duplicate: 676m2 same GERS as 88002624 vs station 18x26.3ft"; Lane 72001083/72001082 "duplicate GERS packet … merged/oversize footprint"; Yamhill 87000335 "1675m2 merged Dayton block shared with neighbouring listings" |
| Orientation wrong | 1 | <1% | Benton 13000804 "6.2x17.9m long axis N-S … vs nomination 8.0m-wide east front x13.5m long" |
| Address/name mismatch | 1 | <1% | Multnomah 93000450 "116m2/9x13m … vs nomination 71.5x28ft 2.5st; point 16.4m, address 9.4m from footprint — rematch" |
| Missing / no footprint (part) | 1 | <1% | Multnomah 74001713 "contributing rectory … has no footprint in this GERS — rematch/add rectory footprint" |
| Demolished / gone | 0 | 0% | — (no held reason cites demolition) |

Reading: Oregon held is overwhelmingly a footprint-geometry problem
(merged/oversize 196 + fragment 39 = 235/265, 89%), not an evidence or
identity problem. That matches the Montana Tier C experience: latest-
Overture re-check + candidate rejection/reassignment within a +1 km
envelope, with delineated-lobe modelling where the polygon articulates
the historic block (cf. Bookman north block, tranche 5).

## Held by county

| County | Held | Merged/oversize | Fragment | Other cats |
|---|---:|---:|---:|---:|
| Multnomah | 63 | 40 | 13 | 10 |
| Jackson | 34 | 28 | 3 | 3 |
| Marion | 19 | 14 | 3 | 2 |
| Clackamas | 16 | 13 | 2 | 1 |
| Lane | 15 | 10 | 2 | 3 |
| Yamhill | 14 | 11 | 2 | 1 |
| Deschutes | 9 | 6 | 2 | 1 |
| Douglas | 8 | 7 | 0 | 1 |
| Josephine | 8 | 7 | 0 | 1 |
| Coos | 7 | 6 | 1 | 0 |
| Wallowa | 7 | 5 | 0 | 2 |
| Washington | 7 | 5 | 1 | 1 |
| Benton | 6 | 5 | 0 | 1 |
| Clatsop | 6 | 3 | 3 | 0 |
| Linn | 6 | 5 | 1 | 0 |
| Polk | 6 | 5 | 0 | 1 |
| Umatilla | 6 | 3 | 3 | 0 |
| Klamath | 4 | 3 | 0 | 1 |
| Malheur | 4 | 4 | 0 | 0 |
| Wasco | 4 | 3 | 1 | 0 |
| Hood River | 3 | 3 | 0 | 0 |
| Lincoln | 3 | 2 | 1 | 0 |
| Union | 3 | 2 | 0 | 1 |
| Crook | 2 | 2 | 0 | 0 |
| Baker / Jefferson / Lake / Morrow / Tillamook | 1 ea | — | — | — |
| Columbia / Curry / Gilliam / Grant / Harney / Sherman / Wheeler | 0 | 0 | 0 | 0 |

29 of 36 county files carry held entries; top 6 counties
(Multnomah, Jackson, Marion, Clackamas, Lane, Yamhill) hold 161/265 (61%).

## Rematch-feasible ranking (prep recommendation, not yet commissioned)

Feasibility = probability a +1 km latest-Overture re-check (STAC release,
buildings/addresses/places, candidate rejection/reassignment, delineated-
lobe rule, footprint-fit ≥2.5 judge) can publish the existing sculpt or a
light re-sculpt, without new evidence or identity work.

1. **First tranche — lobe-modelled merged (20) + orientation/address (2)
   + duplicate/shared delineated (3).** Form already sculpted on the
   historic lobe; re-check whether latest Overture split the polygon or
   the lobe is delineated enough to publish assumptive (Bookman
   precedent). Cheapest wins, statewide, county-batched by index owner.
2. **Merged/oversize general (remaining ~176).** Batch by county in
   held-count order: Multnomah (40) → Jackson (28) → Marion (14) →
   Clackamas (13) → Yamhill (11) → Lane (10). Urban counties first:
   denser address/place evidence for reassignment, and OSM building
   splits are likeliest to have landed since the queue release.
   Per-target +1 km envelopes, not whole-county, per Montana precedent.
3. **Fragment/partial (39).** Needs the full-building polygon: check
   adjacent polygons in the same envelope for the missing mass
   (clubhouse/church/block fragments). Multnomah 13 of these; do with
   tranche 2 Multnomah pass to share envelopes.
4. **Rematch-unspecified + wrong/contradicted (14).** Same envelope
   pass, but expect more held-unmatched outcomes; identity evidence
   (address sequence, name/place) decides.
5. **Complex/district (4) + missing-part (1).** Identity first
   (which contributing building, main-building-only rule), then
   footprint; do not force single footprint over ensemble.
6. **Evidence-blocked other (2 not-digitized/substitute).** Source
   retrieval first; footprint work cannot publish these alone.

Suggested first Oregon commission when ready: Multnomah lobe-modelled +
merged subset (largest pool, shared envelopes, urban address evidence),
one county index owner at a time, same-agent judge labelled if depth-
limited, footprint-fit <2.5 stays held. No Oregon edits in this prep.
