---
nrhp_ref: '86000368'
name: Chatahoochee County Jail
state: georgia
county: chattahoochee
city: Cusseta
address: Mt. Olive and Boyd Sts.
gers_id: 3cd1ed61-8146-4c9a-8731-0ffb0f190fb4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; assumptive 21.2m score18.8
lon: -84.7757074
lat: 32.30668147
eave_height_m: 7.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000368
sculpt: sculpt.py
anchor:
  lon: -84.7757074
  lat: 32.30668147
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b8d2c66ca43155c055ec7948422740401690acb2a53155c06db87eb0422740403a4f86f4a53155c074dd4a6540274040db91a0aea43155c0c7516ffc3f274040b8d2c66ca43155c055ec794842274040
  bbox:
  - -84.7757541
  - 32.3066402
  - -84.7756607
  - 32.3067227
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; assumptive 21.2m score18.8
  sculptor_agent: 8fa42212-29d3-46ac-97c3-1d34dafa0a16
  judge_agent: 378a1bf2-2a64-4333-8c3f-c5490d86ba0e
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000368 — Chatahoochee County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf`
(= candidate, judge fix round). Status held: awaiting re-judge.

5. Judge j-ga2 2/2/2/3/2=2.2 HELD, footprintProblem unsure-match, leaveOffMap identity unverified (unchanged). Stage-5 fix: low metal roof (ridge 7.75m) behind brick parapet/cornice, central bay flush, narrow barred windows with iron bars, legible steel front door, smaller chimney/stepped parapet. Identity NOT verified by this fix. Awaiting re-judge.

## Evidence

1902 Chattahoochee County Jail: two-story square brick fireproof structure, original metal roof, Romanesque arched window/door openings, extended second story of central bay, iron bars on windows, steel plate doors, no jailer residence/kitchen. Photo 1 of 7 viewed (front, photographer facing northeast): tall square brick block, stepped parapet, central projecting bay upper floor, tall narrow arched windows, brick chimney, corbelled cornice.

## Match decision

Chosen 3cd1ed61 score 18.8, dist 21.2m, area 58.6m2, height 6.33m. Nearest cc5447d4 (25.4, 14.6m) explicitly REJECTED: Overture height 4.1m is one-story, incompatible with documented/photo two-story jail; chosen candidate height/square plan converge. identity_held: assumptive <=25m match, no name/address evidence.
Anchor = footprint ring vertex-mean (-84.77570740, 32.30668147), never the NRHP
point (-84.77543632399994, 32.30669775700005).

## Model / stages / palette / heights

1. Massing rooted in the footprint outline/sub-blocks per evidence.
2. Openings/features: bay rhythm, doors, windows per Section 7/photos.
3. Refinement: bands, porch/towers/chimneys/signage bands as documented;
   lettering not modelled.
Heights eave 7.3 m / total 8.6 m. Palette wall
[0.52, 0.3, 0.24, 1], roof [0.38, 0.38, 0.4, 1], accent [0.16, 0.16, 0.18, 1], texture
brick. Gaps/inference: identity_held per match note; barred windows modelled stage-5; roof/parapet form from photo; rear elevation undocumented.
Mapillary not used.

## Judge reviews

# Judge — 86000368 Chattahoochee County Jail (independent judge j-ga2)

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: A steep prominent hip roof and projecting central-bay box replace the photo's low-pitch metal roof behind a parapet/cornice with a flush extended second-story central bay; the front door and barred windows do not read in the render.
footprintProblem: unsure-match
leaveOffMap: "identity unverified — assumptive 21.2 m match (score 18.8, no name/address evidence); do not publish until identity is confirmed"

Evidence: Nomination Section 7 (two-story square brick fireproof jail, original metal roof, Romanesque arched openings, extended second story of central bay, iron bars, steel plate doors, no jailer residence/kitchen) and Photos 1, 3 and 5 viewed (tall square brick block, corbelled cornice/parapet, low metal roof barely visible, tall narrow barred windows with shallow arches, central front door, modest chimney, stepped central parapet). Render viewed (cache-ga2/judge-j-ga2/render-86000368.png).

Critique: Massing/roof 2 — square two-story mass is right, but roof pitch/prominence and the projecting upper central box contradict every photo. Openings/bays 2 — openings are oversized pointed-arch black voids; photos show narrower rectangular barred windows, and the render front shows steps to a blank wall with no legible steel door. Features 2 — cornice band, stepped parapet and chimney are attempted but oversized; iron bars, the jail's defining detail, are absent. Materials/color 3 — brick with dark metal roof is correct in palette; trim band is too pale/prominent vs the brick corbelled cornice. Footprint fit 2 — chosen candidate (score 18.8, 21.2 m, 58.6 m2, height 6.33 m) was preferred over a nearer one-story candidate on height/square-plan convergence, but there is no name/address evidence and identity is held; the model also projects the central bay outside the square footprint.

Regression/detail check: Openings are regular in spacing but wrong in shape/scale (pointed vs shallow-arched barred rectangles) — a detail regression against the photos. No statue/spire-type error; chimney is oversized. Fix round: first verify identity; then lower the roof behind the parapet, make the central bay flush, shrink openings to barred shallow-arch rectangles, restore the front steel door, and reduce chimney/cornice.

## Re-judge — rj-ga2 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Identity remains unverified, and in the render the steel front door and iron bars do not read — the front wall below the central upper window is blank above the steps, so the jail's defining barred openings are not legible.
footprintProblem: unsure-match
leaveOffMap: "identity unverified — assumptive 21.2 m match (score 18.8, no name/address evidence); do not publish until identity is confirmed"

Evidence: Re-read Section 7 in cache-ga2 (two-story square brick fireproof jail, original metal roof, Romanesque arched openings, extended second story of central bay, iron bars, steel plate doors, no jailer residence/kitchen) and viewed Photos 1, 3 and 5 (tall square brick block, corbelled cornice/parapet, low metal roof, tall narrow barred windows, central front door, modest chimney, stepped central parapet). Fresh render cache-ga2/rj-ga2/render-86000368.png viewed; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — low roof behind brick parapet/cornice, flush central bay and smaller chimney/stepped parapet are a clear improvement and match the photos' square block. Openings/bays 2 — narrow windows are coded regularly, but front door and bars are occluded/not legible and visible windows render as bow-tie voids rather than shallow-arched barred rectangles. Features 3 — parapet, cornice band, stepped parapet and chimney present; bars/steel door are coded yet do not read, and side windows lack visible bars. Materials/color 3 — brick/dark metal palette correct, trim now less pale/prominent. Footprint fit 2 — assumptive 21.2 m match with no name/address evidence; height/square-plan convergence only, identity held.
Regression/detail check: Opening spacing stays regular and no spurious features were added; detail failure is legibility/shape of barred openings and the missing front door in render. Next fix: verify identity first; then make steel door, shallow arches and iron bars render on front and sides.
