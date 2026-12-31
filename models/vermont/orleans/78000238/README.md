---
nrhp_ref: '78000238'
name: Hayden, William, House
state: vermont
county: Orleans
city: Albany
address: S of Albany on VT 14
gers_id: f730401b-6bdc-43fb-a231-a85d320cc015
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Removing the 22
  m wing/servants mass to the documented 31x26 ft granite foundation and cellar hole, triangular gable
  windows, raised granite foundation, pilaster capitals and pseudo-Palladian triple window fix the stage-3
  largest discrepancy with no mansion massing/chimney regression; still held because the rear long elevation
  and west gable-end elevation are blank (no 6/6 sash), the entrance lintel and Ionic columns protrude
  as a porch instead of the recessed granite posts/lintel with sidelights/transom in Section 7 and photo
  1, and the cellar slab reads as a patio.
lon: -72.39006345909091
lat: 44.709853754545456
eave_height_m: 7.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000238
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Removing the 22
    m wing/servants mass to the documented 31x26 ft granite foundation and cellar hole, triangular gable
    windows, raised granite foundation, pilaster capitals and pseudo-Palladian triple window fix the stage-3
    largest discrepancy with no mansion massing/chimney regression; still held because the rear long elevation
    and west gable-end elevation are blank (no 6/6 sash), the entrance lintel and Ionic columns protrude
    as a porch instead of the recessed granite posts/lintel with sidelights/transom in Section 7 and photo
    1, and the cellar slab reads as a patio.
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
footprint_problem: 'merged/oversize: 487m2 footprint merges mansion (35x48ft), restored wing and outbuildings;
  modelled mansion + wing at documented scale, garage not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.39006345909091
  lat: 44.709853754545456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000e8830ab3f51852c08a366c00db5a464053510658f51852c0e87aec78dd5a4640893cee00f41852c04d2cf015dd5a46409b937252f31852c0fe4eeed2e15a4640b256a30df61852c04529c69ee25a4640118dee20f61852c03f6c8e18e25a46400b4048bbf61852c0a4d5da45e25a46403a37120df71852c0e1b1440ce05a46402942ea76f61852c0a5c7a5e0df5a4640d55a9885f61852c04c3a257bdf5a464052befb3ef71852c0821fd5b0df5a464063e135f9f71852c0e9e280a7da5a464040c39b35f81852c01f9a1eb9da5a4640e0ba6246f81852c00dd30847da5a464087414fb9f81852c04fc29668da5a464045f30016f91852c02002b3e7d75a464099f4f752f81852c0981ea8aed75a4640ce7d8340f81852c0cd5f7c2cd85a4640ed0f94dbf61852c0b59377c4d75a46402eba06c7f61852c08bcc1253d85a464011001c7bf61852c0d9976c3cd85a4640d0b46911f61852c0bae81a1cdb5a4640e8830ab3f51852c08a366c00db5a4640
  bbox:
  - -72.390203
  - 44.7097071
  - -72.3898512
  - 44.7100409
publishable: false
---

# 78000238 — Hayden, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30, and
rendered with `pipeline/render_gltf_png.py` for a regression check against
the stage-3 render. Independent stage-3 judge: HELD, mean 2.80 (full
review in `JUDGE.md`). **Stage-5 awaiting independent re-judge — quality
verdict PENDING, no score claimed for stage 5.**

## Evidence (Section 7 read; nomination photos viewed)

- Brick Greek Revival mansion 35x48ft, 2.5 stories, 5 bays wide x 4 deep, centred entrance east facade, pedimented gable ends, raised granite foundation.
- Brick pilasters with granite capitals form recessed panels (5 front, 3 south, 4 north), bracketed cornice, granite entrance posts/lintel with Ionic columns, pseudo-Palladian triple window above.
- 6/6 sash with granite sills/lintels, triangular gable windows, sheet-metal roof, four chimneys in Georgian pairs. Burned 2.5-story brick wing 31x26ft + servants wing formerly attached. Photos show mansion front/gable, historic wing left.

## Match decision

Chosen f730401b score33.6 name William Hayden House dist22.6m; rejected 085a9108 (same name, 68m2, 55.9m) as small outbuilding/garage fragment. Anchor = footprint ring vertex-mean (-72.39006345909091, 44.709853754545456), never the
NRHP point (-72.39017383099997, 44.710216623000065). Identity: assumptive-named (score 33.6, name match, 22.6m).
Footprint problem: merged/oversize: 487m2 footprint merges mansion (35x48ft), restored wing and outbuildings; modelled mansion + wing at documented scale, garage not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/ridge 11.8m from 2.5-story mansion, steep c.60deg gable pediments in text/photos; Overture height 12.3m corroborates.
5. Fix round (stage 5, addressing the stage-3 judge's largest discrepancy): 22 m two-story wing and servants block removed entirely; the burned 31x26 ft (9.4x7.9 m) wing is now shown only as its granite foundation and cellar hole, as documented at listing (the modern restored wing inside the merged footprint is not built, and is labelled as such); triangular gable windows replace the disc; raised granite foundation, granite pilaster capitals, Ionic entrance columns with sidelights and transom, and pseudo-Palladian triple window added. Mansion massing, chimneys and bay rhythm unchanged.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
