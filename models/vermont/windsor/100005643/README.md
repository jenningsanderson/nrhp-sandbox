---
nrhp_ref: '100005643'
name: Stockmayer, Walter and Sylvia, House
state: vermont
county: Windsor
city: Norwich
address: 48 Overlook Dr.
gers_id: 469803a4-c5aa-4d6b-b1cf-710f199ef459
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): carport opened as a roof plane on slender columns, skylight glazing/ridge ribs,
  board-and-batten battens, glass south facade. Still held: central skylight reads as a flat dark panel
  rather than a raised low-pitch glass gable, footprint merges house+carport.'
lon: -72.30539175714286
lat: 43.72764878571429
eave_height_m: 3.2
total_height_m: 3.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005643
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): carport opened as a roof plane on slender columns, skylight glazing/ridge ribs,
    board-and-batten battens, glass south facade. Still held: central skylight reads as a flat dark panel
    rather than a raised low-pitch glass gable, footprint merges house+carport.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: footprint merges house+carport; modelled as two flat blocks + glass gable, substitute
  sources, flagged
sculpt: sculpt.py
anchor:
  lon: -72.30539175714286
  lat: 43.72764878571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000a736dd578a1352c0ff08c38025dd45404c2723788d1352c01118906225dd45407cabbf6f8d1352c0dc3818a023dd4540e1568b998e1352c04d7e309523dd4540467bbc908e1352c0bf6d5cb521dd4540c39f3c878d1352c04e2844c021dd45409a208f858d1352c06c13dd6921dd454000db66cf8a1352c07246de8321dd45402a5a14d18a1352c0a154b1e721dd4540602ef367891352c0ef4d1df521dd45409cea7f6f891352c077fddd9623dd4540de978e94881352c0b2b96a9e23dd4540134f2ca6881352c0b093556c27dd45404212ac608a1352c0109c8e5b27dd4540a736dd578a1352c0ff08c38025dd4540
  bbox:
  - -72.3055786
  - 43.7275822
  - -72.3052112
  - 43.7277656
publishable: false
---

# 100005643 — Stockmayer, Walter and Sylvia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: Wikipedia/Seven Days 2026-12-30.
- 1961 Usonian Mid-Century Modern house by Allan Gelbin, single story, irregular roughly rectangular footprint, board-and-batten + metal-framed glass, concrete foundation.
- Flat membrane roof except central low-pitch glass gable skylight; south facade primarily glass with deep overhanging eave; open carport to right.

## Match decision

confident (point-in-footprint, score 90). Chosen 469803a4-c5aa-4d6b-b1cf-710f199ef459 score 90.0, dist 0.0m,
area 373.9m2, Overture height 3.9, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.30539175714286, 43.72764878571429), never the NRHP point [-72.30539799999997, 43.727614000000074].
Footprint problem: footprint merges house+carport; modelled as two flat blocks + glass gable, substitute sources, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.2m flat, glass gable 5.0m; Overture height 3.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Substitute-source: flat roofs and glass south facade read, but open carport is modelled as a solid enclosed block, central glass gable skylight renders as an opaque dark pyramid, board-and-batten texture absent.

Stage-5 changes, addressing that discrepancy first: carport opened up (roof plane on slender columns, fascia, no enclosing walls), central skylight in dark glass with glazing/ridge ribs, board-and-batten battens on the south facade. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
