---
nrhp_ref: '06001112'
name: Merchants National Bank Building
state: oklahoma
county: coal
city: Lehigh
address: SW corner of Main and Railway Sts.
gers_id: 0b415383-9003-43c3-9380-1de482fdc7c1
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 7.9m score 32.1, footprint
  16.2x10.3m/146m2 smaller than nomination 70x34ft/221m2 (truncated ML footprint);
  awaiting judge'
lon: -96.22505233
lat: 34.46412586
eave_height_m: 10.4
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001112
sculpt: sculpt.py
anchor:
  lon: -96.22505233
  lat: 34.46412586
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008add8838670e58c0e958ef81673b41408ac67f26670e58c0fb0b981b673b4140140f8354650e58c0605b3ffd673b41404f6c4fda650e58c0b72407ec6a3b41406072480f680e58c02f2d8fda693b4140062ae3df670e58c077b17ad1683b41408964236b680e58c0f4d25e8e683b4140a766c526680e58c0ae122c0e673b41408add8838670e58c0e958ef81673b4140
  bbox:
  - -96.2251232
  - 34.4640825
  - -96.2249347
  - 34.4642005
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 7.9m score 32.1,
    footprint 16.2x10.3m/146m2 smaller than nomination 70x34ft/221m2 (truncated ML
    footprint); awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001112 — Merchants National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: identity_held: assumptive nearest 7.9m score 32.1, footprint 16.2x10.3m/146m2 smaller than nomination 70x34ft/221m2 (truncated ML footprint); awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1907 Merchants National Bank, Lehigh: 2-story red brick, 70x34ft, short side N to Main, long side E to Railway, recessed NE corner entry on polished red granite column, round-arch openings, cream/buff brick highlights, flat asphalt roof behind parapet (36ft N parapet, 30ft S), pyramidal corner tower with pressed-tin shingles + rounded spire/finial, corbelled parapet pilasters. Photos 1-4 viewed: N front 2 arched bays, E side 5 arched bays both floors, tower behind NE corner, plain W party wall, rear 3 bays.

## Match decision

Chosen GERS `0b415383-9003-43c3-9380-1de482fdc7c1` v4, score 32.1, dist 7.9 m,
area 146.4 m², sources Microsoft ML Buildings. nearest 7.9m score 32.1 margin 22.6, SW corner Main/Railway convergence; area smaller than nomination = truncated, identity_held. Frame u=N-S long axis, front=+u end, east=-v side.
Anchor = footprint ring vertex-mean (-96.22505233, 34.46412586), never the NRHP point
(-96.22489923199998, 34.46404551400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8.1,8.1] v[-5.15,5.15] m, u at 106°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

5. Judge fix (stage 5): flat asphalt roof darkened (was pale blue-grey); taller 36ft north parapet. Truncated footprint unchanged — still held. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 10.4 m / total 15.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — coal/06001112 (independent judge, ok2-0/1 tranche)

Scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: truncated footprint 146 m2 / 16.2x10.3 m vs nomination 70x34 ft (221 m2), shortening the long east elevation
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Two-story red-brick bank with NE pyramidal pressed-tin tower and finial, granite corner column, round-arch bays (2 north, 5 east), buff highlights and parapet pilasters matches photos; flat roof colour is too pale blue-grey for asphalt. Regression/detail: arches regular; tower/spire silhouette correct, footprint length is the defect.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Dark flat roof/taller N parapet fixed; truncated 146m2 footprint vs 221m2 nomination unchanged (too-small).
