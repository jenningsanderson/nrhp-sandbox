---
nrhp_ref: '76000842'
name: Thomas County Courthouse
state: kansas
county: thomas
city: Colby
address: 300 N. Court
gers_id: 1b8494cc-da47-4d84-aea8-4858eb980ec6
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.04286399
lat: 39.39609236
eave_height_m: 10.6
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000842
sculpt: sculpt.py
anchor:
  lon: -101.04286399
  lat: 39.39609236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009d2b4a09c14259c07946b64eb7b243407fcd8305c14259c006346cefaeb24340ecbdf8a2bd4259c05932c7f2aeb24340817dcfa3bd4259c04c50c3b7b0b24340e7d2aef8bc4259c0e10f9ab8b0b24340dbb1c7fabc4259c0201b92a4b5b243408d70a47dbd4259c08b5bbba3b5b2434058d00f7ebd4259c06104e852b7b243409d2b4a09c14259c07946b64eb7b24340
  bbox:
  - -101.043032
  - 39.3959636
  - -101.0427839
  - 39.3962196
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000842 — Thomas County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD 3/3/3/3/4 = 3.2 (footprintProblem none); stage-5 fix awaiting re-judge.

## Evidence

1906-07 Richardsonian Romanesque red-brick courthouse; five-story west tower projecting from west facade, stone steps to Syrian-arch main entrance, carved imposts/string course with county name/date, Seth Thomas four-face clock, pyramidal spire with wall dormers, projecting west wings with 3 aligned windows/story incl half-basement, arched 2nd-story windows, bracketed/dentilled entablature broken by central wall dormer per wing, hipped roof now off-white asphalt shingles (orig slate); N/S central wall dormer flanked by chimneys, stone balustrade, two-story archway, 2 windows/story each side; E facade tall central chimney, 3 windows/floor each side, stepped-back ends with dormers. Photos PDF viewed (west front).

## Match decision

Chosen GERS `1b8494cc-da47-4d84-aea8-4858eb980ec6` v3, score 115.0, dist 0.0 m,
area 568.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 115.0 point-in-footprint + name-sim 1.00, dist 0, area 568.2m2, margin 115 over next; stepped east footprint modelled as main block + east projection.
Anchor = footprint ring vertex-mean (-101.04286399, 39.39609236), never the NRHP point [-101.04286853899998, 39.39596874700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.2×21.3 m frame (u at 90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, dormers/porch/steps/signage masses as documented; lettering not modelled.
5. Fix (judge largest discrepancy: Syrian arch on facade plane behind tower, single clock disc): arch, imposts, tower lights and inscribed panel moved onto the tower front plane; clock discs added on all four tower sides; spire wall dormers added E/N/S (documented plural), spire narrowed/steepened, east roof junction cleaned (hip now meets main block at v=-3.4, ridge 12.0), brick darkened toward documented red. Regression check vs stage-3: bay rhythm unchanged, no undocumented features.

Eave 10.6m (2 stories+half-basement), ridge 14.2, tower/spire total 24m from photo proportion vs 28.2m front; Overture height 11.79m noted, not used as total. Gaps/inference flagged in held_reason, match decision and
evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos (or text-only, where noted) were the evidence base.

## Judge reviews

# Judge — 76000842 Thomas County Courthouse

Independent judge (ks2), not the sculptor. Evidence: nomination Section 7 and Photos
(cache-ks2-2) vs render of candidate.gltf. 1906-07 Richardsonian Romanesque red-brick
courthouse, five-story west tower projecting from the west facade, stone steps to a
Syrian-arch entrance, inscribed string course, Seth Thomas four-face clock, pyramidal
spire with wall dormers, projecting west wings with three aligned windows per story
including half-basement, arched second-story windows, bracketed/dentilled entablature
broken by central wall dormers, hipped off-white roof, N/S central dormer flanked by
chimneys with two-story archway, east tall central chimney.

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: the Syrian-arch entrance is placed on the facade plane behind the projecting tower rather than in the tower base, and the four-face clock is modelled only as a single west disc, so the tower front does not read as documented.
footprintProblem: none

Critique: massing/roof 3 — main block, east projection, tower and pyramidal spire are
present, but the pale hipped roof dominates, the spire is squat, and the east roof
junction throws an odd triangular flap in the render. Openings/bays 3 — west wings have
the documented three aligned windows per story with arched second story, and N/S and rear
rhythms are regular; stepped-back east ends and their dormer windows are weak. Features 3
— dormers, flanking chimneys, tall east chimney, string-course panel, steps and spire
corner pinnacles are attempted, but clock faces, spire wall dormers, balustrade and
bracket/dentil detail are simplified. Materials/color 3 — red-brick code and off-white
roof match the nomination, though the render washes brick toward tan. Footprint fit 4 —
point-in-footprint named match, score 115, stepped footprint modelled as main block plus
east projection.

Regression/detail check: window rows are regular with no overlapping-window regression;
spire is correctly a pyramidal spire (not a statue), chimneys/dormers are present in kind,
county-name/date signage is represented only by a blank panel. Fix the tower-base arch,
add clock faces on all tower sides, and clean the east roof junction.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + Photos (cache-ks2-2) vs stage-5 render, compared with stage-3.
Final scores: 3/3.5/3.5/3/4 = 3.4
Verdict: HELD
Largest discrepancy: clock now reads on tower sides and arch/panel moved to tower front, but pale hipped roof still dominates, tower/spire remains squat and boxy-dormered vs photo, and a triangular east roof flap persists in render.
footprintProblem: none
Critique: massing/roof 3, openings/bays 3.5 (regular three-per-story west wings, arched second story), features 3.5 (four clock faces, spire wall dormers, chimneys, string panel; bracket/dentil/balustrade simplified, signage blank panel), materials/color 3 (off-white roof correct, red brick washes tan), footprint fit 4 (point-in named match, stepped plan modelled).
Regression/detail check: window regularity preserved vs stage-3, no overlapping openings; pyramidal spire correctly not statue, chimneys/dormers present in kind.
