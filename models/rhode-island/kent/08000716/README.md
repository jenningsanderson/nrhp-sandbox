---
nrhp_ref: 08000716
name: William B. Spencer House
state: rhode-island
county: Kent
city: West Warwick
address: 11 Fairview Ave.
gers_id: 03e0e9ea-9efe-432b-a805-86f699c81e48
overture_version: 4
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.53300583571429
lat: 41.71973847857142
eave_height_m: 8.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000716
sculpt: sculpt.py
anchor:
  lon: -71.53300583571429
  lat: 41.71973847857142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000376277cb1fe251c07338a91e1fdc44400812256b1ee251c0c0bb4b981fdc4440bbeaa6391ee251c03e9bb0581edc444027d5e3631ce251c0730a97fa1edc4440572b6e371ce251c09d19b3db1ddc4440e675c4211be251c0e569543b1edc4440693dd7521be251c0678aef7a1fdc444046ddbd921ae251c0c0e95dbc1fdc444028f224e91ae251c0f5520ceb21dc4440e0ccf9731be251c0d1aa3bbb21dc4440333e82d11be251c094fce31824dc4440f77bbd561de251c08f3fac9223dc44409e1c4f151de251c0609335ea21dc444043df821120e251c0d196cee220dc4440376277cb1fe251c07338a91e1fdc4440
  bbox:
  - -71.5332073
  - 41.7196612
  - -71.5328719
  - 41.7198516
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: 5b05ce57-3aaf-4bf2-b15d-424969fa80d1
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000716 — William B. Spencer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1869-70 Italianate/Italian Villa, wood-frame clapboard, 2.5 storeys, high granite-block foundation, cross-gable roof crowned with octagonal cupola (Section 7).
- Asymmetrical L: front (east) projecting end-gable block, large side wing on north with 1-storey porch sheltering main entrance (double-leaf doors, elliptical transom, paired square posts, bracketed cornice, arched spandrels), telescoping gable-roofed extensions west, small 1-storey flat-roofed south wing with own entry.
- Front gable: tripartite round-head windows under elaborate hoods 1st/2nd storeys, smaller pair 3rd, balcony with heavy balustrade; corner quoining, deep eaves with paired brackets/modillions raked in gables, 2/2 and 1/1 sash with heavy cornices; 3-sided bay north end of north wing.

## Match decision

Chosen 03e0e9ea score 26.5 dist 13.5m area 299.2m2, nearest footprint <=25m flagged assumptive; irregular L outline (27.8x21.1m) fits documented L plan with west extensions + south wing. Rejected 1534074c (22.9m, north neighbour) and 72067abe (29.6m east across Fairview Ave). Identity: assumptive but convergent.
Chosen GERS 03e0e9ea-9efe-432b-a805-86f699c81e48 (Overture version 4, score 26.5, dist 13.5m, area 299.2m2).
Anchor = footprint ring vertex-mean (-71.53300583571429, 41.71973847857142), never the
NRHP point (-71.53291071799998, 41.71997005600008).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m/ridge 11.4m/cupola 13.2m from 2.5 storeys + octagonal cupola in nomination/photos; Overture ML height 6.41m is an under-read for 2.5 storeys.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

5. Stage-5 judge fix (HELD mean 3.20): octagonal cupola enlarged/raised
   (drum r1.6 m to 13.0 m, cone to 14.4 m) so it crowns the crossing;
   documented 3-sided bay added at north end of north wing (projects past
   footprint edge, flagged); front tripartite round-head windows split into
   centre + side lights under bracketed hoods; granite foundation raised to
   1.6 m with water table on all main blocks; porch paired posts + arched
   spandrels. Regression check vs stage-3 render: regular openings kept, no
   silhouette detail invented beyond nomination; assumptive identity NOT
   cleared. `rounds/stage-5.gltf` = candidate, rebuilt clean, rendered.

## Judge reviews

# Judge review — 08000716 William B. Spencer House

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.20)
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Octagonal cupola is buried/undersized at the crossing and the documented 3-sided north bay is absent, so the Italian Villa silhouette does not read in render
footprintProblem: true - assumptive nearest-footprint match (score 26.5, 13.5 m); irregular L outline converges with documented plan but identity remains provisional

Justification: Massing captures L plan, projecting east gable, north wing, telescoping west extensions and flat-roof south wing; cross-gables present. Openings: tripartite round-head front windows collapsed to single wide arches, hoods reduced to bands, balcony present. Features: brackets/quoin strips/porch columns present but arched spandrels, paired posts and north bay missing. Materials: cream clapboard and dark roof plausible, granite foundation only a low dark band vs documented high foundation. Regression/detail: stage-3 adds regular openings/bands over stage-1 without irregular-window regression; identity provisional, not contradicted. Render: judge-render.png from rounds/stage-3.gltf (=candidate.gltf) vs cache-kent-2 photos/text.

Fixes: Enlarge/raise cupola with visible octagonal drum; add 3-sided north bay; split tripartite windows into three lights with hoods; raise granite foundation band; verify identity against address/aerial before clearing assumptive flag.

## Re-judge — stage-5 (independent, did not sculpt)

Rendered rounds/stage-5.gltf (=candidate.gltf) to rejudge-render.png; compared
with stage-3 judge-render.png, README stage-5, sculpt.py and cache-kent-2
nomination text/photos. Pass bar: mean >=3.5, no category <3, footprint >=3.

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.30)
Verdict: HELD
Largest discrepancy: Added 3-sided north bay is full-height (prism 0-8.2 m + pyramid to 9.3 m, two window storeys) and projects past the footprint, but Section 7 documents a single-story three-sided bay
footprintProblem: true - assumptive nearest-footprint match (score 26.5, 13.5 m) identity still provisional, and stage-5 bay now extends beyond the footprint edge

Justification: Real gains vs stage-3: octagonal cupola enlarged/raised (drum r1.6 m, cone to 14.4 m) now visibly crowns the crossing in render; front tripartite round-head windows split into centre + side lights under bracketed hoods; granite foundation raised to 1.6 m with water table; porch paired posts + arched spandrels present. Those lift openings/features. But the bay fix overbuilds the documented single-story bay into a second full-height wing, offsetting the massing gain and worsening footprint fit; cupola drum is also bulky. Cream clapboard/dark roof remain plausible. Regression/detail: window/bay rhythm stays regular, no irregular-window regression; the bay height/footprint excursion is a new silhouette regression, not evidence-based complexity. Identity not cleared. Next fix: cut bay to one storey with bracketed cornice inside/near footprint, then re-verify assumptive identity.
