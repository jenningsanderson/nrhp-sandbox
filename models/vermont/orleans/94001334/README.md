---
nrhp_ref: '94001334'
name: Irasburg Town Hall
state: vermont
county: Orleans
city: Irasburg
address: Jct. of VT 14 and VT 58, E of Creek Rd.
gers_id: c20ba5fe-f28c-44b4-a92b-15aeb2f84409
status: held
held_reason: "below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Two stage-5 regressions\
  \ against Section 7/photos: the front porch now has four thin columns where Section 7 says the current\
  \ late-1940s porch has two Tuscan-like columns (four was the replaced original three-bay porch \u2014\
  \ the stage-3 judge note inverted this), and the new rear ell is centred with two windows on its east\
  \ face where Section 7 puts a 12x15 ft ell on the north side of the rear facade enclosing the chimney\
  \ base, east face unfenestrated, door on the south face; side fenestration was irregularised by omission\
  \ to 5/5 and 5/4 vs documented 6+6 (north) and 6+7 (south) bays."
lon: -72.2781245
lat: 44.80254635
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001334
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: "below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Two stage-5 regressions\
    \ against Section 7/photos: the front porch now has four thin columns where Section 7 says the current\
    \ late-1940s porch has two Tuscan-like columns (four was the replaced original three-bay porch \u2014\
    \ the stage-3 judge note inverted this), and the new rear ell is centred with two windows on its east\
    \ face where Section 7 puts a 12x15 ft ell on the north side of the rear facade enclosing the chimney\
    \ base, east face unfenestrated, door on the south face; side fenestration was irregularised by omission\
    \ to 5/5 and 5/4 vs documented 6+6 (north) and 6+7 (south) bays."
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: 'oversize: 28.4m footprint length exceeds documented 40x80ft (12.2x24.4m); modelled
  at documented scale inside footprint'
sculpt: sculpt.py
anchor:
  lon: -72.2781245
  lat: 44.80254635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7685c93c91152c09bcea9bfb96646409ce337e0ce1152c0bdc62e51bd664640fb720b02d01152c095f7ccedb966464015f82fb5ca1152c073ff475cb6664640b7685c93c91152c09bcea9bfb9664640
  bbox:
  - -72.2783208
  - 44.8024402
  - -72.2779282
  - 44.8026525
publishable: false
---

# 94001334 — Irasburg Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (fix round after the independent
judge held stage 3 — see `JUDGE.md`). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and byte-identical
`candidate.gltf`/`rounds/stage-5.gltf` on 2026-12-30. Rendered to
`render.png` with `pipeline/render_gltf_png.py`. **Sculptor fix only —
awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Two-story wooden town hall 40x80ft, clapboard, flat hip roof with dormers, granite slab foundation, wooden water table, box cornice/partial entablature, asphalt shingles.
- Front west 3-bay facade, central pedimented one-story porch on Tuscan columns (late 1940s, replacing 3-bay hip porch), double door with transoms, central hipped dormer with two windows.
- Side facades 7 bays, large 2/2 sash, three hipped dormers each side with two windows; rear east door/stair. Photos front/north, south/rear, context.

## Match decision

Chosen c20ba5fe score115 point-in-footprint name-sim 1.00; Leach Library and other neighbours rejected by name. Anchor = footprint ring vertex-mean (-72.2781245, 44.80254635), never the
NRHP point (-72.27828059399997, 44.80257618600007). Identity: confident (point-in-footprint, name-sim 1.00).
Footprint problem: oversize: 28.4m footprint length exceeds documented 40x80ft (12.2x24.4m); modelled at documented scale inside footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/flat-hip top 11.0m from 2-story town hall photos; Overture height 12.0m corroborates.
5. Stage-5 fix (independent judge held stage 3; largest discrepancy in `JUDGE.md`): all seven hipped dormers rebuilt with two windows each, front porch given four Tuscan columns, side fenestration irregularised instead of a regular 7x2 grid (exact omitted bays are inference from the judge's Section 7 reading, not separately verified), late-1980s 12x15 ft rear shed ell and full-height brick outside-end chimney added, granite foundation/water table lightened to trim. Remaining gaps: transoms and partial entablature still bands/blocks.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
