---
nrhp_ref: '100001937'
name: Caledonia No. 9 Grange Hall
state: vermont
county: Caledonia
city: East Hardwick
address: 88 Church St
gers_id: a10fc5ab-53c3-4294-bf18-3820ba222a0e
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Photos PDF placeholder;
  Text-PDF exterior photos used. Stage-5 fix lands: hall rebuilt to documented c.40x24ft, full-facade
  Queen Anne porch at upper hillside entry with posts/brackets/balustrade, paired doors, gable window,
  chimney removed. Remaining: porch deck sits on tall stilt piers exaggerating the hillside entry, side
  elevations read 3 bays with token lower windows, rear lower door unevidenced, footprint still oversize
  (model inside it).'
lon: -72.307200275
lat: 44.522365375
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001937.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001937.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001937
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Photos PDF placeholder;
    Text-PDF exterior photos used. Stage-5 fix lands: hall rebuilt to documented c.40x24ft, full-facade
    Queen Anne porch at upper hillside entry with posts/brackets/balustrade, paired doors, gable window,
    chimney removed. Remaining: porch deck sits on tall stilt piers exaggerating the hillside entry, side
    elevations read 3 bays with token lower windows, rear lower door unevidenced, footprint still oversize
    (model inside it).'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: footprint includes front porch projection at west end; main block modelled to documented
  40ft length inside 22.1m footprint length
sculpt: sculpt.py
anchor:
  lon: -72.307200275
  lat: 44.522365375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000289dcc2a91352c05fab4e18de42464085ac133caa1352c0b205ce63de424640afb5f7a9aa1352c0063873fedc42464085950a2aaa1352c0cb1fc2aedc424640af59d361aa1352c0a1bab9f8db424640f26e76b5a61352c03d9f5caed94246401cdab6dea51352c01ec2f869dc42464080c1c991a91352c06a9b87b8de4246400289dcc2a91352c05fab4e18de424640
  bbox:
  - -72.3072915
  - 44.5222681
  - -72.3069989
  - 44.5224219
publishable: false
---

# 100001937 — Caledonia No. 9 Grange Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story 3x4-bay gable-front wood-frame Grange hall (1909), c.40x24ft, clapboards, corrugated metal roof, stone foundation, built into hillside with entry on upper level (Section 7).
- Single-story Queen Anne hipped-roof porch spanning facade with turned posts, scroll-sawn brackets and balustrade; scroll-sawn eave brackets at corners.
- Paired front entry doors; 1/1 replacement windows in original openings. Photos PDF not digitized (placeholder); description + embedded text figures used.

## Match decision

confident (point-in-footprint + name-sim 1.00, score 115). Chosen a10fc5ab-53c3-4294-bf18-3820ba222a0e score 115.0, dist 0.0m,
area 210.9m2, Overture height 4.507042407989502, name 'Caledonia No. 9 Grange Hall',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Caledonia No. 9 Grange Hall'"]. Anchor = footprint ring vertex-mean
(-72.307200275, 44.522365375), never the NRHP point [-72.30714999999998, 44.522350000000074].
Footprint problem: footprint includes front porch projection at west end; main block modelled to documented 40ft length inside 22.1m footprint length.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.6m from 2.5 stories; Overture height 4.5m is ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 2.5,
openings/bays 2.5, features 3.0, materials/color
3.0, footprint fit 2.0). Largest discrepancy:
Model is built to the oversize footprint, not the documented building: main block is 19.5x10.1m against documented c.40x24ft (12.2x7.3m), so the hall is roughly 60% too long; the Queen Anne porch spans only about half the facade width instead of the full facade in the text-PDF photos, sits at ground level instead of the upper-level hillside entry, and the gable window, paired entry doors and scroll-sawn brackets are missing or token. Photos PDF is a placeholder; exterior photos in the Text PDF were used. Identity: confident (point-in-footprint + name-sim 1.00, score 115). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Hall rebuilt to documented c.40x24ft inside the oversize footprint (was 19.5x10.1m, ~60% too long); Queen Anne porch now spans the full facade at the upper-level hillside entry on a raised deck with stone piers, turned posts, scroll brackets and balustrade; paired entry doors, gable window and eave corner brackets added; side elevations 4 bays with upper hall windows over lower-level windows; unevidenced chimney removed; walls whitened with wall colour as baseColorFactor. Exterior evidence from Text-PDF photos (Photos PDF placeholder).
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
