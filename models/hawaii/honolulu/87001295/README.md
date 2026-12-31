---
nrhp_ref: "87001295"
name: "CINCPAC Headquarters"
state: hawaii
county: Honolulu
city: Pearl Harbor Naval Base
address: "Makalapa Hill, Pearl Harbor Naval Base (street not for publication)"
gers_id: 27b7d3aa-8577-4794-90ac-a34751aad1dd
status: finished
held_reason: null
footprint_problem: none
lon: -157.9354599
lat: 21.36262135
eave_height_m: 10.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001295
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge after stage-5 fix (rejudge-6.json); see JUDGE.md"
  evidence_label: "nomination Text Section 7 (NPS cache); Photos interior only, no exterior view; fix-agent render viewed (fresh render timed out, panelization-heavy); rebuild exit 0, candidate hash = rounds/stage-5.gltf"
sculpt: sculpt.py
anchor:
  lon: -157.9354599
  lat: 21.36262135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000500000090db2f9fecbd63c0da1ce736e15c3540d1089167f2bd63c0ad736781d15c35407b7203f4f1bd63c0cf0c874ac85c35403a45a22becbd63c0fdb50600d85c354090db2f9fecbd63c0da1ce736e15c3540
  bbox: [-157.9358404, 21.3624312, -157.9350794, 21.3628115]
publishable: true
---

# 87001295 - CINCPAC Headquarters

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 3, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/ plus stage-5 fix, rendered
render.png and compared with photo evidence. No generic generator, no
photo textures. County index/README are the coordinator's; not touched.

## Evidence

Nomination Text Section 7 read in full (cache); Photos PDF is a single interior press-conference photo, no exterior view. Text: 1942 white reinforced-concrete HQ on Makalapa Hill, originally 2 stories + bombproof basement, 3rd story added by early 1945; upper stories encircled by wide lanais/verandas eliminating interior corridors; separate concrete protective wall parallel to rear wall with narrow Marine-guarded gateway; large covered entry on front side.

## Match

Strong match per judge: named CINCPAC Fleet Headquarters in Overture, point-in-footprint, polygon overlap 1.00, score 120, 1,290.8 m2. Lanai/entry/rear-wall extents beyond footprint are documented features with unverified dimensions.

## Stages

1. Massing: 3-story flat-roof slab (77.8 x 14.4 m walls), lanai slabs at both upper floors, covered front entry, rear protective wall.
2. Openings/features: lanai columns/rails, window rows, gateway.
3. Materials/refinement: white concrete, parapet/floor bands, entry steps; candidate judged HELD (mean 3.30).
5. Fix round (judge HELD mean 3.30, largest discrepancy invented/non-encircling exterior detail; verdict stays HELD pending independent re-judge): lanai columns/rails wrapped around both ends so upper stories are encircled on all four sides as documented; inferred roof-plant boxes removed; ground-floor front doors/windows alternated with no overlaps; covered entry rebuilt as open columned portico; legacy stage parameters removed from write_model (clean final script); bay rhythm labelled inferred (no exterior photo).

## Palette / heights

Wall [0.93, 0.92, 0.88, 1], roof [0.55, 0.56, 0.55, 1], accent [0.18, 0.24, 0.28, 1], texture stucco.
Eave 10.0 m, total 10.4 m (see sculpt.py; estimated from
text/photo proportions against footprint except where text dimensions noted).

## Judge summary (prior, intact)

Independent judge, stage-3 candidate: mean 3.30, verdict HELD.
Full scores, largest discrepancy and fix instructions in JUDGE.md.
No final verdict/score for the stage-5 fix -- independent re-judge follows.

## Gaps

Footprint problem: none for identity. Exterior bay rhythm, entry size, gateway position, wall height and lanai extent are inferred -- nomination has no exterior photo. Colours grey roof/trim assumed.
