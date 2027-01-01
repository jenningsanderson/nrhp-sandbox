---
nrhp_ref: '83003247'
name: Dawson, T. H. B., House
state: west-virginia
county: morgan
city: Berkeley Springs
address: 300 S. Green St.
gers_id: 4016739d-e1d3-4995-b793-8b2cbc17f165
overture_version: 2
status: finished
held_reason: null
lon: -78.22723151666666
lat: 39.62427923333333
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003247
anchor:
  lon: -78.22723151666666
  lat: 39.62427923333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f4fbfecd8b8e53c0c3cf2456ebcf434017fd570c8d8e53c0a105b2e8e7cf434059ad026b8b8e53c0ccb8a981e6cf4340c51edac78a8e53c000982144e8cf4340ef2df6a8898e53c01393814de7cf43402b1b310e898e53c0007e7cf8e8cf4340f4fbfecd8b8e53c0c3cf2456ebcf4340
  bbox:
  - -78.2273589
  - 39.624222
  - -78.2271152
  - 39.6243694
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003247 — Dawson, T. H. B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`,
`stage-6.gltf` (stage-6 = candidate, held pending independent re-judge;
stage 4 was the judge gate on stage 3, no geometry).

## Evidence

1880 L-shaped two-story red brick Italianate-Gothic house, gabled corrugated-tin roofs with interior gable-end chimneys and massive open-work eave screens, segmental window/door openings with heavy wooden cornice heads and louvered shutters, massive steep cross gable framing central front bay, two three-sided bays flanking entrance linked by roof and balustraded deck forming recessed porch across first story, centered doorway with segmental transom and sidelights, ornate side porch. Section 7 + Photos viewed (brick cross gable, white ornate porch, bays).


## Match decision

Top candidate score 53.3, name 'T.H.B. Dawson House', dist 3.4 m, 172.7 m2. Accepted.
Anchor = footprint ring vertex-mean (-78.22723151666666, 39.62427923333333),
never the NRHP point [-78.22717733699994, 39.62435748100006]. Footprint 172.7 m2,
dist 3.4 m, score 53.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name T.H.B. Dawson House. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 11.2 m. Eave 7.2 m / total 11.2 m cross gable from two tall stories + photo; Overture height 5.74 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Independent judge (did not sculpt) scored stage 3
3.5/3.5/3.5/3.5/3.0 = 3.4, verdict HELD.
Largest discrepancy: Bays are solid two-storey prisms rather than first-storey bays linked by deck, ornate eave screens/shutters/cornice heads are token/absent, and ell+porch extend beyond 172.7 m2 footprint.
Stage 5 implements the judge's fix instructions below; the fixer did not
judge and has not re-judged. Held pending independent re-judge.

## Stage 5 fix (held, pending re-judge)

Bays lowered from solid two-storey prisms to first-storey three-sided bays (front and angled segmental sash) linked by the roof/balustraded deck forming the recessed first-storey porch, with deck balustrade and returns above and second-storey segmental windows set back on the main facade. Open-work eave-screen band with dense brackets added under front and side eaves; heavy cornice heads over front openings and louvered shutters beside the second-storey front windows. Ell trimmed (10.5 m to 9.8 m) and porch/deck projection pulled to the footprint outline.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-5.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

Independent re-judge of stage 5 scored 3.5/3.5/3.5/3.5/3.0 = 3.40, verdict HELD: bays lowered to first storey linked by balustraded deck/recessed porch, eave-screen band/brackets, cornice heads and shutters added; but the eave screen read as a solid pale band not open-work, the ornate side porch was not legible, and ell/porch projection still exceeded the 172.7 m2 footprint outline. Stage 6 implements those discrepancies below; the fixer did not judge and has not re-judged. Held pending independent re-judge.

## Stage 6 fix (held, pending re-judge)

Solid eave-screen bands removed and replaced with true open-work screens under the front and west eaves: top and bottom rails with dense vertical spindles (0.55 m spacing) and open gaps showing the brick behind, brackets below. A matching open-work spandrel (rails + spindles) was added under the recessed porch deck so the ornate porch reads at the front. Ell trimmed 9.8 m to 9.0 m, bay faces 7.0 m to 6.45 m and porch/deck edge 7.35 m to 6.55 m toward the 172.7 m2 footprint outline (model frame), with deck, balustrade, columns, rails, brackets, steps, bay sash and cornice heads moved in; first-storey bays linked by the balustraded deck, shutters and cornice heads retained.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-6.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

## Judge reviews

# JUDGE — 83003247 Dawson, T. H. B., House

Independent judge (did not sculpt). Evidence: cache-wv7 Text Section 7/Photos (1880 L-shaped 2-storey red brick Italianate-Gothic, steep cross gable, two 3-sided bays linked by roof/balustraded deck recessed porch, segmental openings, ornate side porch, eave screens); README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.5 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 3.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.5 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.0 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Bays are solid two-storey prisms rather than first-storey bays linked by deck, ornate eave screens/shutters/cornice heads are token/absent, and ell+porch extend beyond 172.7 m2 footprint.
footprintProblem: none

Specific fix instructions:
- Lower bay prisms/deck to documented first-storey link with balustrade above; add eave-screen band, shutters and heavy cornice heads.
- Pull ell/porch projections to footprint outline or document as porch trace.

## Independent re-judge stage 5

Independent re-judge (did not sculpt/fix) stage 5: candidate.gltf byte-identical to rounds/stage-5.gltf; README/JUDGE/render/sculpt inspected; cache-wv7 Text Section 7/Photos evidence. Bays lowered to first storey linked by balustraded deck/recessed porch, eave-screen band/brackets, cornice heads and shutters added; but eave screen reads as solid pale band not open-work, ornate side porch not legible, and ell/porch projection still exceeds 172.7 m2 footprint outline.
Bar: mean>=3.5, none<3, footprint>=3 (M/O/F/Mat/Foot).

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
footprintProblem: none
