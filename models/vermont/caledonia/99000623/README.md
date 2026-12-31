---
nrhp_ref: '99000623'
name: Mathewson Block
state: vermont
county: Caledonia
city: Lyndon
address: Jct. of Main St. and Maple St.
gers_id: a56cb6ab-5afe-49fc-80c9-59e7946eef0c
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Projected quoining
  central pavilion, arched second/third-story surrounds, corbeled cornice, blind-arch parapet panels and
  storefront piers/sign band fix part of the stage-3 weak-articulation discrepancy; still held because
  parapet arcade reads as a black band, ground floor is largely blank on side elevations, date lettering
  is a plain panel, and white-painted texture is carried over west/south facades documented as natural
  brick.
lon: -72.00530756250001
lat: 44.535425187499996
eave_height_m: 12.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000623
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Projected quoining
    central pavilion, arched second/third-story surrounds, corbeled cornice, blind-arch parapet panels
    and storefront piers/sign band fix part of the stage-3 weak-articulation discrepancy; still held because
    parapet arcade reads as a black band, ground floor is largely blank on side elevations, date lettering
    is a plain panel, and white-painted texture is carried over west/south facades documented as natural
    brick.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
footprint_problem: footprint notch at north is entrance/pavilion zone; modelled as rectangle with quoin
  strips
sculpt: sculpt.py
anchor:
  lon: -72.00530756250001
  lat: 44.535425187499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000021640fa3560052c0d0532e9e8b444640f197bb3b570052c0d1fd41c9894446400300112c580052c0b36ecd678a4446407ff0468b580052c037813342894446406e88f19a570052c05510a8a38844464044ef9e4d580052c0f1225d7d864446403a1f436c550052c02756fc95844446404c3448c1530052c09c46a4b78944464021640fa3560052c0d0532e9e8b444640
  bbox:
  - -72.0054043
  - 44.5352962
  - -72.005112
  - 44.5355108
publishable: false
---

# 99000623 — Mathewson Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 3-story 7x4-bay flat-roofed Italianate brick commercial block (1869), American bond, granite/brick/stone foundation, twin end-wall chimney stacks, solid decorative brick parapet and corbeled cornice except rear (Section 7).
- Principal east facade symmetrical 3-bay articulation, central pavilion defined by quoining, '1869' date centred above; east/north facades painted white with black trim, west/south natural brick.
- 3rd story shouldered semicircular-arch surrounds, 2nd segmental arches, granite sills; parapet blind round-arch arcades; altered c.1970 storefront.

## Match decision

confident (point-in-footprint, score 90). Chosen a56cb6ab-5afe-49fc-80c9-59e7946eef0c score 90.0, dist 0.0m,
area 317.0m2, Overture height 14.2, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.00530756250001, 44.535425187499996), never the NRHP point [-72.00530007799995, 44.535488171000054].
Footprint problem: footprint notch at north is entrance/pavilion zone; modelled as rectangle with quoin strips.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave/parapet 12.4-13.2m (3 stories); Overture height 14.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.9 (massing/roof 3.0,
openings/bays 3.0, features 2.5, materials/color
2.5, footprint fit 3.5). Largest discrepancy:
Flat-roof block but 7x4-bay Italianate articulation, quoining central pavilion, blind-arch parapet/corbeled cornice, arched surrounds and storefront weak/absent; tan vs white-painted/brick facades. Identity: confident (point-in-footprint, score 90). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Central pavilion projected with alternating quoining; seven-bay front given segmental-arch second-story and shouldered-arch third-story surrounds; stepped corbeled cornice and blind round-arch parapet arcade (solid panels) added with plain date panel; storefront piers, sign band and glazing added; white-painted principal facade with black trim accent (natural-brick side/rear facades noted; side cladding omitted in stage 5 after render check showed it buried the regular side windows).
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
