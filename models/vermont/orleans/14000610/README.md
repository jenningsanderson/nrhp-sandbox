---
nrhp_ref: '14000610'
name: U.S. Inspection Station--North Troy, Vermont
state: vermont
county: Orleans
city: Troy
address: 743 VT 243
gers_id: 360cf45b-1085-4f98-a6cd-5d27babfc572
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; White clapboard
  wings, symmetrical 9 m wing massing and shed dormers fix the stage-3 material/dormer failures with no
  regression to brick centre/5-bay front, but both wings now carry 4 garage doors where Section 7 says
  the south wing has three garage bays (north four) - a stage-5 over-symmetrisation; dormers remain protruding
  boxes, canopy has 2 square columns vs documented eight with blank sign band, and rear door/bulkhead/plinth,
  jack arches/keystones and plaque are absent. Photos PDF not digitized, judged on Section 7.
lon: -72.41535768
lat: 45.00566251
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000610.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000610.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000610
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; White clapboard
    wings, symmetrical 9 m wing massing and shed dormers fix the stage-3 material/dormer failures with
    no regression to brick centre/5-bay front, but both wings now carry 4 garage doors where Section 7
    says the south wing has three garage bays (north four) - a stage-5 over-symmetrisation; dormers remain
    protruding boxes, canopy has 2 square columns vs documented eight with blank sign band, and rear door/bulkhead/plinth,
    jack arches/keystones and plaque are absent. Photos PDF not digitized, judged on Section 7.
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'merged complex: footprint merges brick station, both 1-story garage wings and porte-cochere,
  with oversize south tail; modelled as documented complex, tail not built as mass'
sculpt: sculpt.py
anchor:
  lon: -72.41535768
  lat: 45.00566251
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000dd240681951a52c06f0f4240be804640543bc3d4961a52c064f1f67bbd80464006b8205b961a52c08843dbd6bb80464000828307971a52c0edf4de73bb804640d12e956d961a52c02aff5a5eb9804640130ab6b6951a52c0d78a36c7b9804640e4d308a2931a52c075255d8eb28046403218c858921a52c0da46f24bb380464032715067931a52c0a2693f08b7804640c62aeff4941a52c0c3b7b06ebc804640dd240681951a52c06f0f4240be804640
  bbox:
  - -72.4154681
  - 45.0054491
  - -72.4151823
  - 45.005806
publishable: false
---

# 14000610 — U.S. Inspection Station--North Troy, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30, and
rendered with `pipeline/render_gltf_png.py` for a regression check against
the stage-3 render. Independent stage-3 judge: HELD, mean 2.90 (full
review in `JUDGE.md`). **Stage-5 awaiting independent re-judge — quality
verdict PENDING, no score claimed for stage 5.**

## Evidence (Section 7 read; nomination photos viewed)

- Rectangular 1.5-story steep side-gabled Colonial Revival station, American-bond brick, 5-bay symmetrical front, centred paired doors, 12/12 sash with gauged jack arches/marble keystones and sills.
- Flat-roofed metal porte-cochere centred in front; shed dormer 3 bays 8/8 in front roof, larger 4-bay shed dormer rear, brick chimney behind ridge.
- 1-story 4-bay garage wings flank both ends: aluminum clapboard, eaveless hipped roofs, garage doors with transom panels. Photos show white wings, brick centre, canopy.

## Match decision

Chosen 360cf45b score106.4 point-in-footprint name-sim 0.66, 39.9m N-S complex = station + flanking garage wings; rejected f586a1a3 (1.1m rectangle) as fragment/neighbour and 3aa83772 (100.9m, current station) as later building north. Anchor = footprint ring vertex-mean (-72.41535768, 45.00566251), never the
NRHP point (-72.41526539499995, 45.00559297600006). Identity: confident (point-in-footprint, name old U.S. Inspection Station).
Footprint problem: merged complex: footprint merges brick station, both 1-story garage wings and porte-cochere, with oversize south tail; modelled as documented complex, tail not built as mass.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.8m/ridge 8.2m from 1.5-story station photos; Overture height 6.3m corroborates.
5. Fix round (stage 5, addressing the stage-3 judge's largest discrepancy): garage wings rebuilt in white aluminum clapboard (trim material, not brick texture) as symmetrical 9 m, 4-bay wings with transom-panelled garage doors (was asymmetric 8 m/13 m, 3 doors each); front 3-bay and rear 4-bay shed dormers rebuilt as true clapboard shed dormers dying into the roof slopes; flat canopy given square metal beams and a front fascia beam. Brick centre, 5-bay front and hip wing roofs unchanged.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
