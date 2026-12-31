---
nrhp_ref: '87000895'
name: Harding County Courthouse
state: new-mexico
county: harding
city: Mosquero
address: Pine St.
gers_id: a2adf8f4-4857-4b04-81d5-a7f3f59f3565
overture_version: 2
status: finished
held_reason: null
footprint_problem: none
lon: -103.95720539999999
lat: 35.7752006
eave_height_m: 7.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000895
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -103.95720539999999
  lat: 35.7752006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e283e85a45fd59c064f492b53ce34140e283e85a45fd59c0ea18a1e936e341407ff8f9ef41fd59c0ea18a1e936e341407ff8f9ef41fd59c078712c3938e341405b22179c41fd59c078712c3938e341405b22179c41fd59c0172f713f3be341403defc68242fd59c0172f713f3be341403defc68242fd59c064f492b53ce34140e283e85a45fd59c064f492b53ce34140
  bbox:
  - -103.9573581
  - 35.7751133
  - -103.9571295
  - 35.7752902
publishable: true
---

# 87000895 — Harding County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1922 Classical Revival, two-story square white flat-roofed former school/courthouse; projecting dentil/bracket cornice, one exterior brick chimney east, 1/1 windows, metal fire escape north, off-center west portico with pilasters, pediment, French doors + sidelights. Photos 1-2 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `a2adf8f4-4857-4b04-81d5-a7f3f59f3565` v2, score 115.0,
dist 0.0 m, area 379.7 m², Overture name
'Harding County Courthouse', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Harding County Courthouse'"]. Score 115 point-in-footprint, exact name; L footprint 20.6x19.6m, main square block west + small east projection. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.95720539999999, 35.7752006), never the
NRHP point (-103.95728453499999, 35.77517280400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 7.6 m / total 8.1 m from nomination form,
photo proportion and Overture height 7.52266263961792. Footprint problem:
none. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: West portico rebuilt broad (5.6m pediment on paired columns+pilasters, dentil brackets), projecting cornice band+brackets, wider dark 1/1 sash, east projection fenestrated.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Judge reviews

# Judge — 87000895 Harding County Courthouse (harding)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87000895-render2.jpg, sheet
87000895-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.0/2.5/3.5/4.0 = 3.3
Verdict: HELD
Largest discrepancy: Off-center west portico shrunk to a tiny pyramid canopy; broad pediment/pilasters and dentil cornice barely read
footprintProblem: none

## Critique

Square two-story flat-roof massing, east chimney, north fire escape and white wall texture (sampled ~238,232,216) match Section 7/photo. Windows are regular but too narrow/sparse versus the photo's wider 1/1 sash rhythm, and the east footprint projection is a blank slab. Regression/detail: no irregular-window regression, but silhouette detail fails at the portico pediment and projecting cornice.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87000895-s5a.jpg, 87000895-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87000895-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: Portico pediment/cornice dentils still read small against the broad white facade
footprintProblem: none

### Re-judge critique

Square two-story flat-roof massing, dark regular 1/1 sash, east chimney/projection fenestration and white texture now match Section 7/photo; the west portico is a real pediment on columns/pilasters rather than the stage-3 pyramid canopy, and the projecting cornice band is present. Regression vs stage 3: none in window regularity/bay rhythm; fire-escape framing is crude and dentils barely read, but silhouette identity is restored.
