---
nrhp_ref: 08000574
name: Lovington Fire Department Building
state: new-mexico
county: lea
city: Lovington
address: 209 S Love St
gers_id: 404152f9-0c10-4c75-aa4c-f270aa014303
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
lon: -103.3475726
lat: 32.94688535
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000574
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -103.3475726
  lat: 32.94688535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bc783f6e3fd659c06d2b07c43579404098158a743fd659c0f920ba56317940406f850bd43dd659c0522404503179404093e8c0cd3dd659c0c72e51bd35794040bc783f6e3fd659c06d2b07c435794040
  bbox:
  - -103.347623
  - 32.9468174
  - -103.3475222
  - 32.9469533
publishable: false
---

# 08000574 — Lovington Fire Department Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1941-42 one-story International Style fire station/city hall, flat roof/parapet with molded stepping + sky-blue metal band, smooth stucco over concrete brick, original 75x51ft rectangle + rear garage addition, two vehicular bays west facade with FIRE DEP'T panel above, one bay south, 24-light steel casements with transoms west/south, smaller frosted windows north, metal hoods. Photo 1 front elevation viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `404152f9-0c10-4c75-aa4c-f270aa014303` v4, score 34.8,
dist 5.2 m, area 137.0 m², Overture name
None, evidence ['dist 5.2m']. Score 34.8 dist 5.2m; footprint 15.0x9.4m is only the west/front portion of the 75x51ft building, remainder merged into modern Lovington Fire Department footprint east (named alt rejected as modern complex). Modelled front portion with west facade. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.3475726, 32.94688535), never the
NRHP point (-103.34750987599995, 32.94700258800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 4.6 m / total 5.1 m from nomination form,
photo proportion and Overture height 2.8417046070098877. Footprint problem:
split-footprint: front portion only, rest merged into modern station. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Stepped molded parapet on west front with raised center, framed FIRE DEP'T panel (lettering not modelled), white panel bay doors with blue panel rails (was solid blue), larger dark casements, bigger metal hoods west+south, parapet coping.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Rear garage addition modelled as a lower parapeted volume east of the front block with south vehicular bay (panel rails), east/north casements and the sky-blue parapet band continued, so the split footprint no longer truncates the building; FIRE DEP'T panel given letter-like blue bars (lettering itself not modelled); metal hoods changed from over-blue accent to pale trim; casement mullion bars added.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 08000574 Lovington Fire Department Building (lea)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/08000574-render2.jpg, sheet
08000574-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.0/3.0/2.5/3.0/2.0 = 2.7
Verdict: HELD
Largest discrepancy: Only the front portion is modelled; remainder is split into the modern station footprint
footprintProblem: split

## Critique

Flat roof, two west vehicular bays, stucco tone and sky-blue band are recognizable versus Photo 1. Molded parapet stepping and FIRE DEP'T panel are missing, bay doors are solid blue versus white panel doors, 24-light casements shrink to small blue windows, hoods are token. Split footprint caps fit at 2.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/08000574-s5a.jpg, 08000574-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 08000574-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.0/3.5/3.0/2.0 = 3.0
Verdict: HELD
Largest discrepancy: Only the front portion is modelled; the remainder is split into the modern station footprint
footprintProblem: split

### Re-judge critique

Flat roof/parapet, stepped molded front, framed panel, white panel bay doors with rails, larger casements and hoods improve recognition versus Photo 1/stage 3. Regression: hoods/panel are over-blue and lettering is absent (panel reads like a door), and the split footprint caps fit despite the better facade.

## Re-judge (stage 6)
Stepped front, framed panel with letter bars, panel bay doors, casements and paler hoods match Photo 1; rear garage volume now completes the form. Lettering itself is absent and the split footprint still caps fit despite the added volume.
Re-judge scores: 3.5/3/3.5/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Split footprint: remainder merged into modern station footprint
footprintProblem: split
