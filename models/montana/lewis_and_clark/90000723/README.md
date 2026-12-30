---
nrhp_ref: '90000723'
name: Summit Lodge
state: montana
county: Lewis and Clark
city: Helena
address: 30 mi. NW of Helena in Helena National Forest
gers_id: bdf61312-c44d-4ecf-9fe2-ca45840e00e6
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/90000723/JUDGE.md
lon: -112.45376759999999
lat: 46.7972474
eave_height_m: 4.21
total_height_m: 5.76
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000723.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000723.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000723
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/90000723/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.45376759999999
  lat: 46.7972474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000789b374e0a1d5cc02b1895d40966474055f99e91081d5cc0be2d58aa0b6647404ed4d2dc0a1d5cc07ba2ebc20f66474071766b990c1d5cc0e78c28ed0d664740789b374e0a1d5cc02b1895d409664740
  bbox:
  - -112.453894
  - 46.797175
  - -112.453648
  - 46.797356
  index_anchor_offset_m: 2.02
---

# Summit Lodge — NRHP 90000723 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `bdf61312-c44d-4ecf-9fe2-ca45840e00e6`
- Anchor (sculpt origin): lon -112.45376759999999, lat 46.7972474 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.21 m, total 5.76 m. Eave 4.21m/ridge 5.76m from index (Overture height); 60x25ft cabin per nomination.
- Materials: Brown board-and-batten (clapboard texture), rolled green asphalt roof, log posts/railings, pale stone chimney.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000723.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000723.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000723

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "wood frame construction with exterior board and batten siding"
> "measures 60' by 25' overall, with a 5' wide jog at the north end"
> "roof is covered with rolled green asphalt"
> "full width front porch that extends the length of the east elevation"
> "log supports and decorative unpeeled log railings"
> "massive stone chimney rises from the ground level underneath the porch and pierces the porch roof at the northern end"
> "large plate glass window at the north end"

## Improvements by stage

Stage 1 cabin+jog+porch roof massing. Stage 2 log posts/railings, sash + plate glass, stone chimney. Stage 3 log 'M', pier foundation, eave board.

## Gaps / labelled inference

- West/rear fenestration inferred.
- Slope/retaining wall not modeled (flat datum).
- Dining hall/generator/woodshed are separate buildings, excluded.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

East porch rebuilt as attached full-length porch: deck, own subdivided shed roof with fascia beam, thicker log supports, unpeeled-log top/bottom rails + balusters with enlarged central log 'M' on a contrast panel, massive stone chimney (coursed, capped) rising through the porch roof at the north end; board-and-batten strips + 6-light sash rhythm on the east wall, foundation band. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Held fix (re-judge: porch/log 'M'/chimney not legible, overscaled roof): all large planes panelized (<=1.5 m), board-and-batten strips + larger sash/door/gable vent on the south gable end and west rear, north plate glass enlarged, east sash enlarged, porch log supports thickened with rafter tails, bold fascia/top rail, enlarged central log 'M' on contrast backing, porch steps, stone chimney coursing + cap, ridge cap, rolled-asphalt seams on both slopes, eave board, foundation piers. `candidate.gltf` is now stage 6 (7,356 tris; bounds x -10.8..10.2, h -0.6..5.9, z -13.1..8.5); `iteration-6.png` rendered. Note: east porch is edge-on in the fixed isometric view; it is modelled full-length on the east elevation.

## Round 7 improvement (sculptor, not judge — 2026-12-29)

Judge round-6 largest discrepancy (porch/log 'M'/chimney not legible,
overscaled green roof, sparse openings, undocumented round gable vent)
addressed substantially: porch roof rebuilt as a solid segmented dark
log-brown deck stepped up to the cabin wall, separated from the green
main roof by a cream eave board and cream porch fascia with rafter
tails; south+north porch END railings and corner log posts added so the
full-length east porch reads in end/isometric views; central log 'M'
enlarged to full bay width (u -1.95..1.95) on cream backing with thicker
logs; massive stone chimney rebuilt larger (1.95 m) rising above the
ridge (cap 6.30 m, flue 6.52 m) through the porch roof at the north
end; undocumented round gable vent REMOVED (stage-6 only); south gable
reskinned with board-and-batten, paired 6-light sash and door; east
wall full sash rhythm + door, north plate glass enlarged; porch deck
edge, centre steps, foundation piers. Footprint decomposition check:
footprint in frame uv is u -8.7..8.8 x v 0..10.2 m (17.5x10.2 m),
consistent with the documented 60x25 ft cabin plus full-length porch;
no rematch needed. `candidate.gltf` is now stage 7 (10,006 tris; bounds
x -10.8..10.2, h -0.6..6.5, z -13.1..8.5); `iteration-7.png` rendered.
No JUDGE.md or index.yaml edit; not self-judged.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest discrepancy (full-length east porch/log railings/central log 'M' illegible in either azimuth, overscaled green roof, chimney pale striped stack) addressed: porch rebuilt as one clean bay-segmented sloped shed deck with cream fascia over the stepped stage-7 boxes; log posts proud with cream collars; cream top/bottom rails with dark balusters; central 'M' inverted to thick cream logs on a dark backing panel, proud of the railing, with centre steps; porch end railings with diagonal log crosses; chimney reskinned solid stone with three sparse joints, dark cap/flue, rising above the ridge at the north end; main roof lightened to weathered rolled green with horizontal rolled seams on both slopes and a cream ridge cap. `iteration-8.png` is two-panel standard + principal east-porch azimuth (the porch is edge-on in both standard and opposite azimuths). `candidate.gltf` = stage 8 (13,288 tris, 1,922,661 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# 90000723 Summit Lodge — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (20.7x21.3m rotated bbox, h5.8m (nomination 60x25ft = 18.3x7.6m); 1434 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.0 | 2.5 | 2.5 | 3.0 | 2.80 | **FAIL** |

Long low lodge mass and green rolled roof are present, and the stone chimney pierces near the porch. The defining full-length east porch does not read as a porch: posts/railings render as a detached fence line, the porch roof merges into an overscaled main roof plane, the log 'M' railing centrepiece is absent, and 6-light sash/plate-glass rhythm is sparse. Board-and-batten and log-pier foundation are not legible.

**Largest fix:** Rebuild the east porch as an attached full-length porch with its own shed roof, log supports, unpeeled-log railing with central 'M', and the massive stone chimney rising through it at the north end.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 2.5 / 2.5 / 3.5 / 3.0 (mean 2.90)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Overscaled green roof dominates; full-length east porch, log 'M' and massive chimney not legible in iteration-5 view.
- Verdict: **HELD**

## REJUDGE — round 6 (independent judge round6, 2026-12-29)

- Re-judge agent: independent judge round6 (session unknown; did not sculpt this building)
- Viewed: `iteration-6.png` + README evidence/round-6 fix + prior JUDGE verdicts + candidate.gltf bounds/materials. No sculpt/index edits.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 2.5 / 2.5 / 3.5 / 3.0 (mean 2.90)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Largest discrepancy: Defining full-length east porch, log railings/central log 'M' and massive stone chimney are still not legible in iteration-6 (porch edge-on/fragmentary at right, chimney pale stacked boxes behind an overscaled-looking green roof plane); README says porch is modelled, but visible identity remains a brown gable end under a dominant roof, with sparse openings and an undocumented round gable vent prominent.
- Verdict: **HELD**

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.0, features 2.5, materials 3.5, footprintFit 3.5, mean 3.10
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Defining full-length east porch, log railings/central log 'M' still not legible in either azimuth (edge-on/fragmentary at right in iteration-7, stepped brown/green porch roof in opposite); overscaled green roof dominates, chimney reads as pale striped stack. Round vent removed and north plate glass/south sash improved, but identity feature remains unreadable.
- Impossible / missing evidence: No footprint impossibility (17.5x10.2 m decomposition consistent with 60x25 ft + porch); west fenestration/slope inferred. Failure is features/mean, not footprint.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `411ddb4bfed03cef8ebac1b08f954e56c1da658c78d73ef82c94e64766a857f2`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 3.5, mean 3.40
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Principal east-porch panel now reads full-length with posts/rails, central 'M' and solid chimney through porch roof at north end — round-7 illegibility substantially fixed. Still held: overscaled green rolled roof with garish seam triangulation dominates both panels, east sash/plate-glass under porch remain dark and sparse, south windows X-glazed; identity reads lodge+porch but not yet cleanly at map scale.
- Impossible / missing evidence: No footprint impossibility (17.5x10.2 m decomposition consistent with 60x25 ft + porch); west fenestration/slope inferred. Failure is mean.
