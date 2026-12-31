---
nrhp_ref: 09001160
name: Buckeye Union High School School A-Wing
state: arizona
county: maricopa
city: Buckeye
address: 902 E. Eason Ave.
gers_id: a5663b84-a516-4f0b-8204-326a7249f5d2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.5782069
lat: 33.3745322
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001160
sculpt: sculpt.py
anchor:
  lon: -112.5782069
  lat: 33.3745322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000da45877604255cc04ceabaa6f6af4040dfff22c305255cc0062a8826f5af4040b789496e03255cc0328dcb5df0af40405750622104255cc0d905836beeaf4040c2a7943204255cc0ab459feaebaf40408d38ae9003255cc07d85bb69e9af4040f3d5445502255cc0831a193fe8af4040dc99aecc00255cc0a161d630e8af4040cb90195eff245cc09acc785be9af40408ad2399afe245cc040a951a3ebaf4040b956d691fe245cc0e6852aebedaf4040fa14b655ff245cc06d1b4641f0af4040c5a5cfb3fe245cc0ea7ea9faf0af40404fa9b7abfc245cc089c6246df4af4040e90b21e7fd245cc094540152f6af40400664af77ff245cc004dc9843f7af404082c476f700255cc09f86b9eef7af4040b19effc302255cc034ea6ba7f7af4040da45877604255cc04ceabaa6f6af4040
  bbox:
  - -112.5784767
  - 33.3742734
  - -112.5779218
  - 33.3747538
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001160 — Buckeye Union High School School A-Wing

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1928/1930 Spanish Colonial Revival A-Wing 17500sqft, four connected units (admin, E/W wings, auditorium) forming U/L around interior courtyards, one story + basement sections, light beige-peach plaster masonry, gabled Spanish clay tile roofs all sections, cross-gables at south elevation ends, arched entry with art-stone transom, recessed arched niches with keystones/blue-green oval stones at south ends, 108 windows (22+4 south), chimney above boiler room in west courtyard with B emblem (blank). Text read; photos in text.

## Match decision

Chosen GERS `a5663b84-a516-4f0b-8204-326a7249f5d2` v1, score 16.8, dist 72.4 m,
area 1677.6 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate -22.2.
REJECT nearest 209.1m2 fragment and 1851m2 newer school NE; chosen candidate2 area1677.6m2 dist72.4m south, name District Administrative Office, area matches documented 17500sqft=1626m2. identity_held reassignment, NRHP point offset north.
Anchor = footprint ring vertex-mean (-112.57820690, 33.37453220), never the NRHP point
(-112.57828587499995, 33.37540327100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): south elevation rebuilt to documented 22+4 rhythm (22 windows, 11 each side of entry, plus 4 small upper windows); arched niches moved to external south facade ends with keystones and blank oval discs. Reassigned-identity cap unchanged.

Palette wall [0.87, 0.78, 0.66] / roof [0.6, 0.32, 0.24] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 4.8 m / total 8.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09001160 Buckeye Union High School School A-Wing (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF placeholder, photos in text. Identity held: reassigned by area/name convergence.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.0/3.0/3.5/3.0 = 3.20
Verdict: HELD
Largest discrepancy: South elevation has roughly nine windows against the documented 22+4, and the arched niches are placed on an internal wall plane (v=-20) instead of the south facade ends
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

U/L Spanish Colonial Revival massing around courtyards, gabled clay-tile roofs on all sections, cross-gable south ends, central auditorium range, arched entry with trim transom, steps and courtyard chimney match Section 7 in broad form. Beige-peach stucco palette/TEXTURE (renderer-ignored) and tile roofs are correct. Blue-green oval niche stones and the B emblem are absent (blank, honestly).

## Regression + detail check

Regression/detail: cross-gables, arch and chimney are evidenced; niche openings are misplaced/internal, a bbox-opening defect. Reassignment by area/name convergence (72.4 m from NRHP point) caps footprint fit at 3. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Reassigned identity by area/name convergence 72.4 m from the NRHP point caps footprint fit; south windows read as small slits and niche oval stones/B emblem remain blank
footprintProblem: none

Critique + regression: Stage-5 fix verified in front render: south elevation rebuilt to the documented 22+4 rhythm and arched niches moved to the external south facade ends with keystones/blank oval discs, replacing the internal v=-20 placement at stage 3. U/L Spanish Colonial Revival massing around courtyards, gabled clay-tile roofs, cross-gable south ends, central auditorium range, arched entry and courtyard chimney match Section 7; beige-peach stucco palette/texture (renderer-ignored) and tile correct. Regression: none; openings regular/on-plane, identity cap holds footprint at 3.
