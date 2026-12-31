---
nrhp_ref: '82002341'
name: Deer Park Hotel
state: delaware
county: new_castle
city: Newark
address: 108 W. Main St.
gers_id: fbe8f602-dada-4a99-ab1e-f411b8c0f34a
overture_version: 2
status: held
lon: -75.75607395714285
lat: 39.68324281428572
eave_height_m: 10.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002341
anchor:
  lon: -75.75607395714285
  lat: 39.68324281428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000107bfc3960f052c0023addc36fd743401092054c60f052c099220a7778d7434027f911bf62f052c075a84b6b78d74340331af9bc62f052c06a2edc5e77d74340262488a963f052c0edb0d35977d743409164b1a863f052c0ff637cf376d74340cc62bdac64f052c082e673ee76d7434044c4cda964f052c00ba2a47675d74340f04fa91265f052c0e222f77475d74340d2f1e20e65f052c0a10b8fa273d74340735cd77965f052c0e3cc0aa073d743400200b67265f052c0ea81453470d743409d96694565f052c0858ec29a6fd74340107bfc3960f052c0023addc36fd74340
  bbox:
  - -75.7561936
  - 39.6830934
  - -75.7558732
  - 39.6833638
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002341 — Deer Park Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Evidence

Evidence: NPS Text Sec.7 + Photos 54-55 viewed. 3.5-story U-plan, nine bays at south front, American
common-bond brick, belt course at base of third-floor windows, modified hip roof with continuous
molded cornice + asphalt shingles, four gabled dormers (three south, one north), 6/6 sash 1st+3rd
floors, tall 16/12 sash 2nd floor, centre entrance panelled door/transom/sidelights, parapet
chimneys at ends of original five centre bays, 1-story brick/wood rear addition. Wrap porch + corner
tower removed 1951 -- not modelled. MATCH: top candidate chosen, 'Deer Park Tavern', point-in-
footprint, score 109.4, dist 0, 711.5 m2. Identity confident. Footprint U/stepped north side
modelled as east wing + centre + west wing; anchor unverified.

## Match decision

Top candidate chosen: fbe8f602 'Deer Park Tavern' v2, score 109.4, dist 0, 711.5 m2, point-in-footprint.
NRHP point [-75.75596893699998, 39.68321754400006] (never the anchor). Anchor = primary footprint
ring vertex-mean (-75.75607395714285, 39.68324281428572), unverified.
Footprint problem: U-plan stepped north side; rear 1-story addition placement inferred from footprint steps + Photo 55.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 10.2 m, total 13.4 m. Eave 10.2 m (3.5 stories), hip ridge 13.4 m from Photo 54; Overture height 4.54 m is not the building height, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments.

## Uncertainties

- U-plan stepped north side; rear 1-story addition placement inferred from footprint steps + Photo 55.
- Heights are photo-proportion estimates; Overture height (where present)
  is recorded in the match evidence and not used as total height.
- Pending independent judge; status held, quality not yet scored.

## Stage-5 fix (NF20)

Judge's largest discrepancy addressed: three stepped hip roofs replaced by one
modified-hip roof at unified eave 10.2 m / ridge 13.4 m on a common ridge line
(continuous south slope, hip ends, stepped north slopes to each stepped eave),
with the U/courtyard notch left open. Stepped north strip (u>-1.1 to v10.3)
modelled full height; courtyard/stepped-north elevations given regular bays;
1-story rear addition in the notch given north door/sash, west sash and its big
stack (Photo 55). Dormers enlarged; undocumented entrance canopy removed.
Candidate = stage-5 (`rounds/stage-5.gltf`), render checked. JUDGE.md/index
untouched; re-judge pending.

## Judge reviews

# Judge review — 82002341 Deer Park Hotel (NJ20, separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: The single modified-hip U-plan roof is split into three stepped hip roofs at different heights over east/centre/west blocks, and the U courtyard/rear 1-story addition barely read in the render.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — top candidate fbe8f602 'Deer Park Tavern', point-in-footprint, 108 W. Main St., 711.5 m2.

Justification: NPS Text Sec.7 + Photos 54-55 (cache-NC18) viewed; candidate rendered to judge-scratch-NJ20/82002341-render.png and viewed. Massing 3.0: 3.5-story nine-bay south block with stepped north side is correct in extent, but three separate hips and a filled centre lose the continuous modified hip and U plan; rear addition is token-sized. Openings 3.5: nine regular south bays with tall second-floor sash, centre entrance and regular side bays match text; north/east upper windows are irregularly sparse in render. Features 3.0: belt course, molded cornice bands, four gabled dormers (3S/1N in code) and parapet chimneys present; dormers small, entrance canopy is not documented, removed porch/tower correctly omitted. Materials 3.5: brick wall texture averages ~(0.60,0.42,0.35), matching WALL (0.62,0.44,0.36) sandblasted brick (textured, baseColorFactor null); roof (0.34,0.34,0.36) asphalt and cream trim plausible, though photos read paler/whitewashed. Footprint 3.5: point-in-footprint outline followed, stepped north approximated by three blocks; U notch and rear addition placement inferred.

## Re-judge NR17 (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Dormers, belt course and molded cornice remain token/weak, and the U courtyard with rear 1-story addition barely reads in the render despite the unified roof.
footprintProblem: none
Justification: Candidate (=rounds/stage-5.gltf, cmp clean) rendered to judge-scratch-NR17 and compared with cache-NC18 Photos 54-55 + prior JUDGE.md. Stage-5 fix partly verified: one modified-hip roof at unified eave/ridge replaces three stepped hips and undocumented canopy is gone, improving massing; roof plane intersections still look busy and features stay below pass. Regular south/side bays retained, no opening regression. Materials palette: brick texture, WALL [0.62,0.44,0.36] sandblasted brick, roof [0.34,0.34,0.36], trim [0.88,0.83,0.72] (wall baseColorFactor null, textured; photos read paler). Footprint outline followed, U notch inferred. Identity: confident, as prior judge.
