---
nrhp_ref: '81000191'
name: Felton Railroad Station
state: delaware
county: kent
city: Felton
address: E. Railroad Ave.
gers_id: c3425f33-06b0-4653-9ece-0bd4be77d0e8
overture_version: 4
status: held
lon: -75.57595052
lat: 39.01081144
eave_height_m: 3.8
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000191
anchor:
  lon: -75.57595052
  lat: 39.01081144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000783c6a7dbe452c06db9443f648143402a0e5652dde452c073ec455964814340a19d7873dde452c01d716d4d5f814340b3b27dc8dbe452c0173e6c335f8143400783c6a7dbe452c06db9443f64814340
  bbox:
  - -75.5760163
  - 39.0107178
  - -75.5759067
  - 39.0108749
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8cef21f3-8062-4999-8e89-2f3534248f0f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000191 — Felton Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Felton Railroad Station (E. Railroad Ave., Felton). Evidence: NPS Text Sec.7 + Photos viewed (facade/north/south/rear, window/door details, c.1890 view, supplementary SE/NW). 1868 one-story brick 'truncated Italianate' depot, approx 50x24 ft, low-hipped roof, regular round-headed doors/windows, projecting double header-brick arches, central projecting bow-front ticket-office window on facade, waiting rooms flanking with round-headed double doors front+rear, north baggage doorway widened, tall 2/2 sash. MATCH top candidate score 36.4 dist 3.6m area 150.2 (17.0x8.8m ML rectangle, larger than 15.2x7.3m text dims); no name, identity by proximity/rectangular depot plan only - moderate confidence. Frame u north along long axis, v west; facade (tracks) west v=5.28, rear east v=-3.53, u -10.23..6.82. Anchor unverified.

Identity confidence: moderate - top candidate, dist 3.6m, no Overture name; plan/size broadly depot-like but ML rectangle oversize vs text 50x24ft. Chosen GERS c3425f33-06b0-4653-9ece-0bd4be77d0e8 v4,
score 36.4, dist 3.6 m, area 150.2 m2,
Overture height 4.181559085845947, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 3.6m']. NRHP point [-75.57598369799996, 39.010687235000034] (never the anchor).
Anchor = footprint ring vertex-mean (-75.57595052, 39.01081144), unverified.
No Mapillary used; NPS photos sufficient. Cache: cache-K5 (Text/Photos PDFs, extracted text, photo sheets).

Form modelled: 1-story brick depot, low hip roof, bow-front centre facade, round-arch doors/windows, small chimney.
Footprint problem: ML rectangle 17.0x8.8m/150m2 vs text approx 15.2x7.3m; bow projection outside footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/chimneys/porches as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.0 m. Eave 3.9/total 6.0m from Photos proportions (1-story, tall round-arch openings, low hip); Overture height 4.18m below ridge, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

- ML rectangle 17.0x8.8m/150m2 vs text approx 15.2x7.3m; bow projection outside footprint.
- Anchor unverified; heights from photo proportions, not measured.
- Judge review pending (held).

## Stage 5 fix (2026-12-30)
Judge largest discrepancy (oversize ML rectangle, steep hip): plan shrunk to
text 50x24 ft (15.2x7.3 m) centred in the 17.0x8.8 m footprint, eave 3.8 m /
ridge 5.0 m shallow low hip with deep 0.65 m eaves and eave brackets, angled
bow-front ticket office (prism) replacing the rectangular projection, widened
north baggage door. Openings rescaled, regular round-arch rhythm kept.
Rendered and viewed: low shallow hip, regular arches, no regression.
Awaiting re-judge; footprint remains oversize/too-big in index.

## Judge reviews

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Oversize ML rectangle (17.0x8.8 m vs text approx 15.2x7.3 m) stretches the depot and the hip roof reads too tall/steep for the low-hipped shallow roof in photos.
footprintProblem: too-big

Independent critical judge (KJ7, did not sculpt). Rendered candidate.gltf and compared with cache-K5 nomination text/photos (facade/north/south/rear, c.1890 and supplementary views).
Justification: Massing/roof 3.0 — one-story long brick depot and hip form correct, but footprint stretch plus 3.9-to-6.0 m rise makes roof bulkier/steeper than the low, deep-eaved hip photographed; bow-front ticket office is a small rectangular projection, not a bow. Openings/bays 3.5 — regular round-arch doors/windows front, rear and ends match the documented rhythm; widened baggage doorway and double-door character not clearly distinguished. Features 3.0 — eave band, steps and small chimney present; projecting double header-brick arches, deep eaves/brackets and FELTON lettering absent. Materials/color 3.5 — brick palette/texture and dark roof appropriate (render washes walls pale; judged on sculpt palette). Footprint fit 2.5 — ML rectangle ~36% larger in area than text dimensions, bow projects outside it.
Identity: moderate confidence only — top candidate 3.6 m from NRHP point with depot-like rectangle, but no Overture name and oversize plan; not proven wrong-building, hence too-big rather than wrong-building. Regularity/regression: openings are regular, no irregular-window regression; silhouette detail (chimney, bow) simplified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.5/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Oversize ML footprint (17.0x8.8 m) remains — the now correctly sized 15.2x7.3 m depot sits centred inside it, so footprint fit still fails the bar.
footprintProblem: too-big
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match); rendered and compared with cache-K5 photos/text. Stage-5 fix addressed the prior largest discrepancy in the model itself: plan shrunk to text 50x24 ft, shallow low hip (eave 3.8/ridge 5.0 m) with deep eaves and brackets, angled bow-front ticket office replacing the rectangular projection, widened north baggage door. Massing/roof 4.0, openings/bays 3.5 (regular round-arch rhythm front/rear/ends, no regularity regression), features 3.5 (brackets, chimney, steps; projecting double header-brick arches and FELTON lettering still absent), materials/color 3.5 (brick/dark roof). Footprint fit 2.5 — geometry no longer stretches to the ML rectangle, but that rectangle is still ~36% oversize in area, so the model does not fit its GERS outline. Identity: moderate confidence only (top candidate 3.6 m, no Overture name); not proven wrong-building. No complexity added without evidence; silhouette (low hip, bow, small chimney) now matches photos.
