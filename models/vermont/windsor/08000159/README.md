---
nrhp_ref: 08000159
name: Old Christ Church
state: vermont
county: Windsor
city: Bethel
address: Jct. of VT 12 and Gilead Brook Rd.
gers_id: 7f4086e1-66cd-4f8c-91df-60d8883bc805
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified:
  full-height solid tower removed for a small open belfry with pyramidal cap, twin identical entrances
  with steps/hoods. Still held: belfry is a tiny cupola vs the taller tiered, railed belfry in photos,
  and the body is scaled to the oversize footprint (18.4x12.1m vs documented 14.2x10.5m) so proportions
  are inflated.'
lon: -72.64727457000001
lat: 43.87508866
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000159
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified:
    full-height solid tower removed for a small open belfry with pyramidal cap, twin identical entrances
    with steps/hoods. Still held: belfry is a tiny cupola vs the taller tiered, railed belfry in photos,
    and the body is scaled to the oversize footprint (18.4x12.1m vs documented 14.2x10.5m) so proportions
    are inflated.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: footprint oversize vs documented dimensions (may include tower/appendage); mass scaled
  to footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.64727457000001
  lat: 43.87508866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e6d07d946c2952c0e2708b9e00f04540f8b138526c2952c058b55a1602f04540a5b3dd4e6c2952c04cab7c2a02f04540812216316c2952c0935742d202f045408d43fd2e6c2952c0e150aedf02f04540fe710c126c2952c0ab7f6b8203f04540ab73b10e6c2952c075f6df9403f04540585e4df96b2952c05739590f04f04540df910c946f2952c0b60d486705f0454055c26e33702952c070c916ee01f04540e6d07d946c2952c0e2708b9e00f04540
  bbox:
  - -72.6474732
  - 43.8750189
  - -72.6472152
  - 43.8751649
publishable: false
---

# 08000159 — Old Christ Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Federal gable-front wood clapboard church, stone foundation, slate roof over wood shingles, 34.5x46.5ft (Section 7).
- Front (west) elevation two identical entrances on granite slab steps; tower first tier clapboarded with corner boards/frieze, pyramidal hipped metal tower roof.
- Timber frame pegged construction; tall sash windows sides. Photos viewed.

## Match decision

confident-ish (named 'Old Church', 18.4m, score 40.1); footprint 18.4x12.1m larger than documented 14.2x10.5m, modelled inside footprint. Chosen 7f4086e1-66cd-4f8c-91df-60d8883bc805 score 40.1, dist 18.4m,
area 221.3m2, Overture height 9.3, name 'Old Church',
evidence ['dist 18.4m', "name-sim 0.74 'Old Church'"]. Anchor = footprint ring vertex-mean
(-72.64727457000001, 43.87508866), never the NRHP point [-72.64700749799994, 43.87504137700006].
Footprint problem: footprint oversize vs documented dimensions (may include tower/appendage); mass scaled to footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.8m/ridge 8.2m, tower 12.8m; Overture height 9.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Small open belfry on the front roof (photos 2-3) becomes a full-height solid square tower taller than the ridge; twin identical front entrances absent (single side door), model scaled to oversize footprint vs documented 34.5x46.5ft, windows brown.

Stage-5 changes, addressing that discrepancy first: full-height solid tower removed; small open belfry with clapboarded tier, frieze and pyramidal cap on the front roof; twin identical entrances with granite steps and bracketed hoods. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
