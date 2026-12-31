---
nrhp_ref: '78000020'
name: Simon Lillibridge Farm
state: rhode-island
county: Washington
city: Exeter
address: Summit Rd.
gers_id: d232d9c9-ee26-4e9f-ad19-b966e1262c68
overture_version: 4
status: held
lon: -71.71183283636364
lat: 41.57144277272727
eave_height_m: 3.2
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000020
sculpt: sculpt.py
anchor:
  lon: -71.71183283636364
  lat: 41.57144277272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000a56cec6d8eed51c0825da85725c94440fe6c9a2d8fed51c0abae433525c94440a56950348fed51c07c86cb8525c94440f276291a90ed51c06a1bda5b25c94440fe97101890ed51c023275d4425c9444045a0fa0791ed51c0e73cbe1825c9444009cd64ee90ed51c0235ba7db23c94440c2c47afe8fed51c05f45460724c9444069aa27f38fed51c0068ab37d23c944401c9d4e0d8fed51c017f5a4a723c94440cfbaeb118fed51c04dda54dd23c9444076ba3d528eed51c0b848900024c944404c0d7e2c8eed51c0a1b0d52f22c944407d5237618ced51c030c7e18222c9444088cf42a78ced51c0465964e025c944406b8885b58ced51c0871ae0dd25c94440351603da8ced51c051b92ea127c94440883fd4c78ded51c015cf8f7527c9444070e6fcb98ded51c051a5c1c826c94440cfd4905d8eed51c063b48eaa26c944401ca0ea468eed51c0f3fee49425c94440588a89728eed51c0b742588d25c94440a56cec6d8eed51c0825da85725c94440
  bbox:
  - -71.711977
  - 41.5713558
  - -71.7116931
  - 41.5715219
publishable: false
held_reason: match score 30.0 (<34) polygon-overlap only, dist 46.0m from parcel centroid;
  identity provisional
footprint_problem: one-of-several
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
  held_reason: match score 30.0 (<34) polygon-overlap only, dist 46.0m from parcel
    centroid; identity provisional
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: 267a31d9-67a8-4b5e-8c98-7155df0ed3a7
  rejudge_agent: 6f50f812-3c18-4216-a643-aec793d7e413
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000020 — Simon Lillibridge Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000020.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Farmstead: modest story-and-a-half centre-chimney frame house with two ells, plus shed/outhouse/barn/wagon shed and cemetery (photo 1 house from southeast). House faces east, set back from Summit Rd.
- Original house slightly irregular five-bay facade, prominent stone chimney rising well forward of roof ridge; small almost-square gable ell on rear (west, early-19th c.); longer three-bay north ell set back slightly from facade plane (c.1840); enclosed porch behind north ell (1977).
- Long low clapboarded shed behind rear ell almost touching it (connected-architecture appearance), partitioned, ice-house section west; barn about 150ft north, two-storey gable frame/granite — separate building. Front windows enlarged, sash replaced.

## Match decision

Chosen candidate 1 (d232d9c9) score 30.0 polygon-overlap 1.00 dist 46.0m from parcel centroid area 210.0m2: connected east main block + north ell + rear ell + west shed plan converges with Section 7/photo 1. Candidate 3 (92.2m2, north) is barn-scale separate footprint, not modelled; small candidates are outbuildings. Mapillary 300m: 0 panoramas, none used.
Chosen GERS d232d9c9-ee26-4e9f-ad19-b966e1262c68 (Overture 2026-12-16.0 version 4, area 210.0m2).
Anchor = footprint ring vertex-mean (-71.71183283636364, 41.57144277272727), never the NRHP point [-71.71252932177772, 41.571366800103306].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.2m /
   total 6.9m from documented storeys/form and photos
   (Overture height: None).
Gaps/inference: Barn, outhouse, wagon shed and cemetery not modelled (separate footprints); 1977 enclosed porch behind north ell not separated in footprint. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): large stone chimney forward of ridge rising well above it; regular equal-sash five-bay facade and three-bay north ell; main roof pitch lowered; white clapboard house/ells vs weathered shed; 1977 enclosed porch behind north ell separated as low shed volume. Barn/outhouse/wagon shed/cemetery remain separate unmodelled footprints. Panelized; explicit colours.

Stage-7 (re-judge fixes): stone chimney scaled 2.0x2.0 m dark block -> 1.25x1.45 m paler stone (accent lightened), still well forward of the ridge and rising above it, dark banding removed, single light cap; main roof pitch lowered (ridge 5.7->5.35 m); five-bay/three-bay sash widened as proud boxes with meeting rails; 1977 porch eave line/corner posts added. No fix rejected; barn/outbuildings remain separate unmodelled footprints, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours from stage-5 kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

## Judge reviews

# JUDGE — 78000020 Simon Lillibridge Farm

Final scores: 3.5/3/2.5/3/3.5 = 3.1
Verdict: HELD
Largest discrepancy: The prominent stone chimney rising well forward of the roof ridge — the house's signature — is missing.
footprintProblem: one-of-several

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-78000020.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3.5: story-and-a-half house with rear ell, longer north ell and long low shed behind reads as the connected farmstead of photo 1, though the main roof is too steep/tall.
- Openings 3: some facade and ell windows are present, but the slightly irregular five-bay east facade and three-bay north ell do not read at regular sizes; several windows are uneven dark shapes.
- Features 2.5: no chimney at all in the render, despite Section 7's 'prominent stone chimney rising well forward of the roof ridge'; enclosed porch behind the north ell is not separated.
- Materials 3: beige walls/dark roofs versus white clapboard house and weathered shed in photos 1/3; no material distinction between house, ells and shed.
- Footprint 3.5: connected house+ells+shed plan converges with Section 7, but this is one of several farm buildings — barn, outhouse, wagon shed and cemetery are separate footprints and not modelled.

## Regression / detail pass

Silhouette error by omission (chimney) rather than over-complication; regular-ish farmhouse windows made irregular in size. Shed mass is oversimplified to a plain gabled block.

## Concrete fixes

1. Add a large stone chimney on the main house, positioned forward of the ridge and rising well above it.
2. Regularise the five-bay facade and three-bay north ell windows to consistent sash sizes (keeping slight documented irregularity).
3. Lower main roof pitch toward photo 1 and whiten house/ell clapboard; weather the shed differently.
4. Separate the 1977 enclosed porch behind the north ell; note barn/outbuildings remain unmodelled separate footprints.

## Independent re-judge — stage-5
Re-judge scores: 3/3/3/3.5/3.5 = 3.2
Verdict: HELD
Largest discrepancy: The added stone chimney is an oversized dark block that merges with and dominates the main and ell roofs.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3: story-and-a-half house, north/rear ells and long low shed still read as the connected farmstead of photo 1, but roof pitch remains steep and the new chimney mass distorts the silhouette — an over-correction regression from its stage-3 absence. Openings 3: five-bay facade and three-bay north ell are more regular, though sash render as narrow/X shapes. Features 3: prominent chimney forward of the ridge is now present per Section 7 but grossly oversized/dark, and the 1977 enclosed porch separation is barely legible. Materials 3.5: white clapboard house/ells versus weathered dark shed now distinguishes volumes as in photos. Footprint 3.5: connected house+ells+shed plan converges, but barn/outhouse/wagon shed/cemetery are separate unmodelled footprints, hence one-of-several. Held on mean. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: The main roof remains somewhat steep and tall against photo 1, with the chimney cap reading as a hollow frame.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: story-and-a-half house, north/rear ells and long low shed read as the connected farmstead of Section 7/photo 1, with lowered roof pitch improving stage-5. Openings 3.5: five-bay facade and three-bay north ell sash are widened and regular, though triangulation gives some X-shaped panes. Features 3.5: the scaled-down paler stone chimney now sits well forward of the ridge at plausible size without dominating, fixing the stage-5 oversized dark block; enclosed-porch separation remains barely legible. Materials 3.5: white clapboard house/ells contrast with the weathered dark shed and roofs as in the photos. Footprint 3.5: connected house-ells-shed plan converges with Section 7, but barn, outhouse, wagon shed and cemetery are separate unmodelled resources, hence one-of-several. No regression from stage-5; meets the pass bar. Candidate.gltf hash-matches rounds/stage-7.gltf (verified sha256).
