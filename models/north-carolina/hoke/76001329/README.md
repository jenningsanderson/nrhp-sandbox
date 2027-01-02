---
nrhp_ref: '76001329'
name: Puppy Creek Plantation
state: north-carolina
county: hoke
city: Rockfish
address: NW of Rockfish on SR 1409
gers_id: 49d1a164-7aab-428c-bdfc-27f5d0482883
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -79.12902725000001
lat: 35.02111123
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001329
sculpt: sculpt.py
anchor:
  lon: -79.12902725000001
  lat: 35.02111123
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005c81d71d41c853c0c9fbdde0b08241405049e70d41c853c027e43911b3824140c8c738903fc853c0ceb2ddf3b28241406375f5743fc853c097d52ab0b6824140c0cde2c542c853c0f03499f1b6824140d826bad342c853c08ca37213b5824140434d3e8743c853c0d99cde20b58241408425c39643c853c0452bf702b3824140a8b926ee42c853c0f8318bf5b28241408a7269fc42c853c05ee9c605b18241405c81d71d41c853c0c9fbdde0b0824140
  bbox:
  - -79.1291253
  - 35.0210229
  - -79.1288731
  - 35.021208
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 69132d1d-7844-4baf-9406-ce5164b00781 ncB3 (clay partial from 8492d9ef
    ncB)
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001329 — Puppy Creek Plantation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NARA nomination text read via catalog.archives.gov search extract, no photos viewed. McGregor-Lamont House, ca.1821 two-story frame Federal house, four bays wide x two bays deep (nomination text; secondary summaries say three-bay - nomination followed), plain weatherboard, gable roof with composition shingles, high brick pier foundation infilled with cinder block, exterior end brick chimneys 1-to-5 common bond with single stepped shoulder and molded cap, one-story shed porch across main (south) facade, corresponding rear shed section, twentieth-century one-story rear ell; main facade two entrances (six-panel doors, molded mitered surrounds) with 6/9 sash window on each side of the doors, flush sheathing under porch, identical windows upper main facade/rear and flanking chimneys at first story, NO second-level end windows, boxed eaves with molded cornices, tapered beaded rake boards, porch on chamfered posts with slim rectangular baluster railing and center-bay entrance. Wall color not in extract - pale weatherboard is inference.

## Match decision

score 34.8 (>=34) margin 34.8 over next candidates, dist 5.2m, area 339.4m2 including porch/rear shed/ell footprint extents; identity by proximity + house-scale footprint, no name/address corroboration in Overture - flagged.
Chosen GERS `49d1a164-7aab-428c-bdfc-27f5d0482883` v4, score 34.8, dist 5.2 m,
area 339.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-79.12902725000001, 35.02111123), never the NRHP point
(-79.12892828499997, 35.02099545500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/roof form per evidence above (u at 0°).
2. Openings/features: documented bay rhythm, doors/windows, porch/tower/portico as applicable.
3. Refinement: bands/cornice/steps/columns/chimneys as documented; ornament simplified.

Eave 6.4m inferred from two stories on high pier foundation; ridge 8.8m inferred gable; Overture height 3.40m inconsistent, not used. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — hoke/76001329

Scores: 3/3.5/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: proximity-only identity (score 34.8, no name/address corroboration) and oversized one-storey east ell/hip roof dominate the Federal house
footprintProblem: unsure-match

Massing/roof: two-storey gabled main block, south shed porch, rear shed and rear ell present, but ell is broad/tall with hip roof and may misread footprint extents; rear shed partition approximated. Openings/bays: four-bay front with two entrances and flanking sash, upper four bays, first-storey end windows and no second-level end windows follow nomination; rear/ell windows invented. Features: porch posts/rails/centre steps, boxed eave band and stepped exterior end chimneys; foundation is solid band not high piers infilled. Materials/color: pale weatherboard inferred (color not in extract), composition roof and brick chimneys plausible. Footprint fit: house-scale and 5.2m away but no corroboration; including porch/shed/ell extents leaves identity/completeness unsure.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: front windows/doors regular four-bay rhythm; end chimneys stepped and prominent, no dormers/signage, porch silhouette correct in kind.
