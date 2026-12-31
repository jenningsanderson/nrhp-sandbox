---
nrhp_ref: '100005062'
name: Maple Hill Farm
state: vermont
county: Windsor
city: Norwich
address: 65 Maple Hill Rd.
gers_id: eb1c64f5-a645-4184-b9d4-74d402f097c2
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): ell shortened, two interior chimneys, pilastered entrance with transom and pedimented
  porch; mustard colour retained. Still held: ell remains a long low wing rivalling the main block, one
  chimney renders detached/floating in one azimuth, assumptive polygon identity.'
lon: -72.3008949
lat: 43.7353296
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005062
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): ell shortened, two interior chimneys, pilastered entrance with transom and pedimented
    porch; mustard colour retained. Still held: ell remains a long low wing rivalling the main block,
    one chimney renders detached/floating in one azimuth, assumptive polygon identity.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3
  - 2
footprint_problem: assumptive within farm polygon, substitute sources; ell inferred from footprint step,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.3008949
  lat: 43.7353296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009723bfd9411352c0cdf9731b1ede45402d488ecf3f1352c0d106600322de45402c8a0dcc401352c0837d851623de45400e260f55421352c00135102620de4540a26f1cc2421352c090792e9d20de45407eef2543441352c086a9d2bb1dde45401aebd10a421352c0e09ee74f1bde4540c7aaf70a411352c068aacc391dde45409723bfd9411352c0cdf9731b1ede4540
  bbox:
  - -72.3010414
  - 43.7352085
  - -72.3007697
  - 43.7354458
publishable: false
---

# 100005062 — Maple Hill Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute web sources 2026-12-30: Wikipedia/Norwich town plan.
- c.1789 Georgian farmhouse by Peter Olcott, two stories, timber frame, hipped roof, two interior chimneys (town plan says central chimney), mustard-yellow in recent photo description.
- Three barns (two English c.1789, dairy barn), henhouse, corn crib separate, not modelled.

## Match decision

weak polygon reassigned: eb1c64f5 (222m2) house+ell; 808m2 candidate is merged barns, rejected. Chosen eb1c64f5-a645-4184-b9d4-74d402f097c2 score 30.0, dist 126.0m,
area 222.8m2, Overture height 4.283787727355957, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.3008949, 43.7353296), never the NRHP point [-72.30015302353503, 43.73646826493118].
Footprint problem: assumptive within farm polygon, substitute sources; ell inferred from footprint step, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/hip 8.8m; Overture height 4.3m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5, openings_bays 2.5, features 2, materials_color 3, footprint_fit 2).
Largest discrepancy: Substitute-source: mustard colour captured but ell is an oversized 1-story gabled wing rivalling the main block, single chimney vs documented two interior (or central) chimneys, entrance surround/pilasters absent, windows brown; assumptive polygon identity.

Stage-5 changes, addressing that discrepancy first: ell shortened to a subservient wing, two interior chimneys, pilastered entrance surround with transom and pedimented porch entablature. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
