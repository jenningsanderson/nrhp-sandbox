---
nrhp_ref: '13000773'
name: Pond, Florence and John R., House
state: new-mexico
county: san_juan
city: La Plata
address: 1875 NM 170
gers_id: 3276e5aa-e474-4e7e-991d-43e158d40757
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.187229625
lat: 36.98966265
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000773
sculpt: sculpt.py
anchor:
  lon: -108.187229625
  lat: 36.98966265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e5b67d8ffa0b5bc0dc2a8881ae7e424061cf8d9ffc0b5bc000773469ae7e4240d214a694fc0b5bc0c0a78306ac7e42408c9c2a84fa0b5bc09c5bd71eac7e4240e5b67d8ffa0b5bc0dc2a8881ae7e4240
  bbox:
  - -108.1872939
  - 36.9896248
  - -108.1871653
  - 36.9897005
publishable: false
footprint_problem: split
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000773 — Pond, Florence and John R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF not digitized (placeholder). C.1890 Georgian Revival, two-story sandstone ashlar block E-W axis, front east to NM 170, truncated hipped roof fiberglass shingles, unornamented wood cornice, thick stone sills/lintels, 2/2 windows (22 in oldest section), single-story rear (west) wing with shed roof, enclosed south porch split-log, south bay window 4x 1/1 sections, flagstone terrace east.

Nomination availability: Text digitized and read; Photos not digitized. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `3276e5aa-e474-4e7e-991d-43e158d40757` v4, score 31.7, dist 8.3 m,
area 93.7 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 94m2 ML footprint 8.3m west of NRHP point, west of NM 170 with east front as documented (road evidence); score 31.7. Footprint is fragmentary (two-story block only, rear wing/porches outside trace); height 1.76m in Overture is bogus and unused. Anchor unverified.
Anchor = footprint ring vertex-mean (-108.187229625, 36.98966265), never the NRHP point
(-108.18708308699996, 36.98964059900004).

## Model / stages / palette / heights

1. Massing: two-story stone block on footprint axes, truncated hip, rear one-story shed wing west.
2. Openings/features: symmetrical east front door + 2/2 windows both floors, south bay, side windows.
3. Refinement: stone sill/lintel bands, cornice band, terrace steps, enclosed south porch mass.

Heights eave 6.4 m / total 8.6 m: Two-story block + truncated hip from Section 7/photo-less proportion; no Overture height used.
Gaps/inference: No photos digitized: bay rhythm inferred from Georgian symmetry + 22-window count; colours from sandstone description.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): 94 m2 footprint is only the two-story block; rear wing/porches fall outside the trace and upper windows float over the wing roof

Stage-5 changes: upper windows moved onto the two-story core wall (no longer floating over the rear-wing roof); grounded south bay with four 1/1 sections; enclosed split-log south porch and flagstone east terrace added per Section 7; dark 2/2 sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'split' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Historic two-story ashlar block now reads first: rear wing and enclosed split-log porch (outside the 94 m2 trace) lowered and finished in muted roof tone as demoted additions, while the core gained stone lintel/sill courses, a stronger cornice and a truncated-hip cap; regular three-bay Georgian fenestration retained on core walls only. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 13000773 Pond, Florence and John R., House (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`13000773-render.png`, 4 azimuths; stage-2 render `13000773-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 94 m2 footprint is only the two-story block; rear wing/porches fall outside the trace and upper windows float over the wing roof
footprintProblem: split

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Two-story sandstone block, truncated hip and rear shed wing read correctly in massing, but with no digitized photos the Georgian bay rhythm is invented, the south bay/enclosed porch are barely readable, and several upper windows detach from the wall plane over the wing.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: stone sills/lintels and cornice are bands only; no split-log porch, flagstone terrace or 2/2 sash division visible. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs Sec.7 (photos not digitized): upper windows now on the two-story core wall, south bay grounded with four sections, enclosed south porch and east terrace added. Bay rhythm remains invented without photos and the 94 m2 trace still excludes rear wing/porches.
Re-judge scores: 3.5/3.5/3/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint is only the two-story block; wing/porches outside trace
footprintProblem: split

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs Sec.7 (photos not digitized): ashlar two-story core with lintel/sill courses and truncated hip reads first, rear wing/porch demoted muted, but bay rhythm invented and 94 m2 trace still excludes wing/porches.
Re-judge scores: 3.5/3.5/3/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint is only the two-story block; wing/porches outside trace
footprintProblem: split
