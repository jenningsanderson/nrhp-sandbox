---
nrhp_ref: 05000948
name: Bennington High School
state: vermont
county: Bennington
city: Bennington
address: 650 Main St.
gers_id: f7bd21b0-03f9-4420-96b3-dfbc4a0e8a41
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7: triple window banks, forward end wings, medallion discs and stone bands were added,
  but the complex still renders as low flat-roofed slabs dominated by rear additions. The 7-bay Beaux
  Arts facade and paired-Corinthian colonnade/entablature/parapet/globe niche are not readable in 4-azimuth
  render, window banks collapse to tiny checker slits, and rear/side walls are blank.'
lon: -73.18963971538462
lat: 42.87876616923077
eave_height_m: 11.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000948
  substitute: Photos PDF not digitized; Section 7 text primary
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7: triple window banks, forward end wings, medallion discs and stone bands were added,
    but the complex still renders as low flat-roofed slabs dominated by rear additions. The 7-bay Beaux
    Arts facade and paired-Corinthian colonnade/entablature/parapet/globe niche are not readable in 4-azimuth
    render, window banks collapse to tiny checker slits, and rear/side walls are blank.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.5
footprint_problem: top candidate rejected as the newer school north of the site; named 'Old Bennington
  High School' footprint reassigned; footprint merges 1913 block with later additions
sculpt: sculpt.py
anchor:
  lon: -73.18963971538462
  lat: 42.87876616923077
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000a0765325254c52c0e596fb896f704540e87008b0234c52c0a35fb6f86f704540116047d2244c52c08d60e3fa7770454029a215ce244c52c0de4c96a47c70454077e970be224c52c0a895f8927c704540cb468c43224c52c034492c2977704540e09ee74f1b4c52c0f79ad486797045407c3bd395194c52c0854f841e7b7045408ed4d6e3194c52c0371c96067e704540346f302f1b4c52c037925f9a7d7045401c2d62331b4c52c0c5d0459e7f704540fee8407b1a4c52c0b39366987f704540db9c94931a4c52c0ab54f59782704540f2c4bd431b4c52c0cfceb3a3827045400a078c3f1b4c52c06f1c678984704540a5c05d51254c52c03937b75384704540abdc5559254c52c0eb0901af85704540de36f8672b4c52c0b624517985704540089f9c572b4c52c064a82ff0817045404fbe8f592c4c52c0ac9cac07827045404fbe8f592c4c52c07d52921a7f704540ccf67c282c4c52c0f8e28bf678704540e4cb553d2a4c52c04bd86d066e704540ebed85b8284c52c0861e317a6e70454086e05dd3284c52c0d3fdf73b6f704540d52df136254c52c02039e34570704540a0765325254c52c0e596fb896f704540
  bbox:
  - -73.1902069
  - 42.8783577
  - -73.1890616
  - 42.8790797
publishable: false
---

# 05000948 — Bennington High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 d496289735f990d4ca634c129b86be73), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1913 Beaux Arts brick school, 7-bay 2-story flat-roofed south facade, forward end wings, grand central colonnaded entrance with paired Corinthian columns (Sec.7).
- English-bond brick, stone water table/cornice/frieze, soldier-course parapet, large window banks; 1939/1958/1975 additions to rear.

## Match decision

reassigned by exact name + 650 Main St programme (score 22.9, 128m from NRHP point); top candidate explicitly rejected. Footprint problem: top candidate rejected as the newer school north of the site; named 'Old Bennington High School' footprint reassigned; footprint merges 1913 block with later additions.
Anchor = footprint ring vertex-mean (-73.18963971538462, 42.87876616923077), never the NRHP point.
Eave 11.0m, total 13.2m; Overture height 10.2.

Materials gap/substitute: Photos PDF not digitized; Section 7 text primary

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5,
openings_bays 2.0, features 2.0, materials_color 3.0,
footprint_fit 2.5). Largest discrepancy: Photos not digitized, judged on Sec.7: 7-bay Beaux Arts facade collapses to flat-roofed slabs with almost no window banks (few slits vs 3-over-3 banks), forward end wings and blind medallion panels are indistinct, grand paired-Corinthian colonnade is thin sticks with no entablature/parapet/globe niche, and stone cornice/frieze/water table are absent.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): 7-bay Beaux Arts facade rebuilt as window banks: triple 3-over-3 banks per bay on both upper levels, forward end wings projected with blind medallion (disc) panels, paired Corinthian columns (thickened, doubled at the centre) carrying a deep entablature/frieze and parapet, globe niche disc over the centre, and stone water table + cornice bands. Flat roofs kept (documented); rear additions left as secondary masses.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 d496289735f990d4ca634c129b86be73). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
