---
nrhp_ref: '90000140'
name: US Post Office--Portales Main
state: new-mexico
county: roosevelt
city: Portales
address: 116 W. First St.
gers_id: fc068f96-0802-4eb9-a71f-1b3d5b2181a2
overture_version: 3
status: finished
held_reason: null
footprint_problem: too-big
lon: -103.33818909285715
lat: 34.18641253571429
eave_height_m: 6.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000140
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -103.33818909285715
  lat: 34.18641253571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000099e1f54fa6d559c018bd0974dc17414093aef435a6d559c0426ac999dc174140999cda19a6d559c0cbc39d66dc174140f95ff8d2a5d559c01805c1e3db174140930a197ea6d559c019c341e7da174140418b5bbba3d559c0399270c6d5174140bf870101a1d559c00211e2cad91741402a66ce44a2d559c0dda45824dc17414078d503e6a1d559c05fdf98afdc17414065051ac7a3d559c04c20802fe0174140ac6928ffa4d559c047c5a464de174140465964e0a5d559c064343c07e0174140b093556ca7d559c0e8d610c1dd17414016a4198ba6d559c0cb67791edc17414099e1f54fa6d559c018bd0974dc174140
  bbox:
  - -103.3383437
  - 34.1862114
  - -103.3379519
  - 34.1865291
publishable: true
---

# 90000140 — US Post Office--Portales Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Single-story red brick Classical Revival post office on raised basement, flat symmetrical five-bay SE facade, centered entry + flanking window bays recessed, granite steps/landing with square limestone buttresses + bronze lanterns, limestone surrounds/panels incl. airplane relief, plain brick parapet limestone coping, flat built-up roof, 3/3 metal sash, SW facade similar. Photo 1 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `fc068f96-0802-4eb9-a71f-1b3d5b2181a2` v3, score 51.1,
dist 2.5 m, area 657.9 m², Overture name
'Portales Post Office', evidence ['dist 2.5m', "name-sim 0.54 'Portales Post Office'"]. Score 51.1 dist 2.5m name Portales Post Office; footprint 23.3x33.9m incl. rear/loading north protrusion. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.33818909285715, 34.18641253571429), never the
NRHP point (-103.33805263099998, 34.186229052000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   41.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 6.2 m / total 7.0 m from nomination form,
photo proportion and Overture height 7.690439701080322. Footprint problem:
includes rear loading protrusion. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Five bays framed by limestone pilaster strips/lintel/water-table so the symmetrical facade and recessed center entry read; airplane-relief panel+disc above entry; enlarged buttresses with lanterns; limestone parapet coping; wider dark 3/3 sash.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Judge reviews

# Judge — 90000140 US Post Office-Portales Main (roosevelt)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/90000140-render2.jpg, sheet
90000140-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.0/2.0/2.0/3.0/3.5 = 2.7
Verdict: HELD
Largest discrepancy: Symmetrical five-bay SE facade with recessed center entry not readable in either view
footprintProblem: too-big

## Critique

Flat roof, raised basement hint, chimney, red-brick texture and rear loading protrusion are present. Limestone surrounds/panels, airplane relief, granite steps/buttresses/lanterns and 3/3 sash are absent; windows are three pale rectangles per side. Footprint includes rear protrusion = too-big.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/90000140-s5a.jpg, 90000140-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 90000140-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Limestone relief panels/airplane motif are token discs and rear loading protrusion is blank
footprintProblem: too-big

### Re-judge critique

Flat roof, raised basement, chimney, red-brick texture and symmetrical five-bay SE facade with limestone pilasters/lintel/water-table, recessed center entry, buttresses/lanterns, steps and coping now read versus Section 7/Photo 1, fixing stage 3. Regression: lantern discs are crude and side/rear walls plain; footprint includes rear protrusion (too-big) but fit is acceptable.
