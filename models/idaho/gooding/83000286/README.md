---
nrhp_ref: '83000286'
name: Gooding College Campus
state: idaho
county: gooding
city: Gooding
address: ID 26
gers_id: eae93942-da02-45ed-9b77-04be2898a87f
overture_version: 3
status: finished
held_reason: null
lon: -114.7098255
lat: 42.922214
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000286
sculpt: sculpt.py
anchor:
  lon: -114.7098255
  lat: 42.922214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a29bfd8172ad5cc01f6adb300a764540679df17d71ad5cc0d925aab7067645405393e00d69ad5cc0b27f9e060c7645408e91ec116aad5cc0f8c3cf7f0f764540a29bfd8172ad5cc01f6adb300a764540
  bbox:
  - -114.710114
  - 42.92208
  - -114.709537
  - 42.922348
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000286 — Gooding College Campus

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Gooding College Campus: two near-identical two-story buff-brick buildings (1917 A 46x150ft, 1920 B 44x156ft) on tall rough stone basement, stone sills/flush square arches, double-hung sash rows, laterally-ridged hipped roof on exposed rafters with low hip-and-ridge dormers (A: 3 front middle broader + ends; B: 5 front), centred outset porch (A enclosed, B open on doubled square columns with parapeted steps). Photos 1-4 viewed. Modelled building is the footprint-matched block; second historic building and modern hospital addition flagged not modelled.

## Match decision

KEPT eae93942 - verified correct despite 75.6 m bbox distance to the NRHP point (point lies between the two college buildings): outline 45.7x12.8 m converges with documented 1917/1920 plans (46x150 ft / 44x156 ft = 14.0x45.7 m / 13.4x47.5 m), area 582.4 m2, polygon-overlap 1.00. Top candidate a2489602 (783.3 m2, 10.4 m) is an irregular merged outline, rejected; cf163016 (2137.2 m2) is the modern hospital. A-vs-B identity still assumptive (five dormers = B). True score/dist now recorded. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `eae93942-da02-45ed-9b77-04be2898a87f` v3, score 30.0, dist 75.6 m, area 582.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.709825500, 42.922214000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 47.0x13.0 m block on footprint axes (u at 21°, front at +v, centre offset OU=0.0 OV=0.0 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.2 m / total 11.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.76, 0.62, 0.42, 1], roof [0.38, 0.34, 0.3, 1], accent [0.62, 0.58, 0.5, 1], texture brick.
Gaps: Complex: only matched building modelled; A-vs-B identity and porch enclosure state unverified. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83000286

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: A-vs-B identity is unverified: five dormers and open porch assume Building B; the second historic building is (correctly for the matched footprint) not modelled.
footprintProblem: none

47x13m two-story buff-brick block on stone basement converges with documented 45.7-47.5m plans and polygon-overlap match; regular double-hung sash rows, hip roof, five dormers, columned porch and steps match photos. Two chimneys are not evidenced in the summary.

## Re-judge after re-root (independent)

Rendered latest rounds/stage-4.gltf at 4 rotations vs nomination Section 7 and
photos in cache-tranche1-0. Materials from sculpt.py constants (wall is
texture-based in glTF); renderer outlines/painter order obscure some openings.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: A-vs-B identity remains unverified (five dormers/open porch assume Building B) and only the footprint-matched one of the two historic college buildings is modelled; porch roof is a plain slab and two chimneys are not evidenced in the summary.
footprintProblem: complex

Re-judged after re-root on latest rounds/stage-4.gltf vs cache-tranche1-0 text/photos: 47x13 m two-story buff-brick block on stone basement converges with documented 45.7-47.5 m plans, regular sash rows, hipped roof, five dormers, columned porch and steps match photos.
