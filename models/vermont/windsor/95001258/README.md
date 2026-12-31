---
nrhp_ref: '95001258'
name: Johnson, Wales N., House
state: vermont
county: Windsor
city: Woodstock
address: 37 US 4
gers_id: 035c04b2-8635-4e32-b1e6-1686ae1dc02d
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; House partitioned
  with wraparound porch, peaked dormer, decorative-shingle gables and twin ridge chimneys, wing distinguished,
  no regression; still held: merged 812m2 footprint''s huge wing/carriage-barn volume still dwarfs the
  5x2-bay house, porch thin, roof flat brown.'
lon: -72.54956962
lat: 43.612161029999996
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001258
quality:
  verdict: HELD
  score: 2.3
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; House partitioned
    with wraparound porch, peaked dormer, decorative-shingle gables and twin ridge chimneys, wing distinguished,
    no regression; still held: merged 812m2 footprint''s huge wing/carriage-barn volume still dwarfs the
    5x2-bay house, porch thin, roof flat brown.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2
  - 2.5
  - 2.5
  - 3
  - 1.5
footprint_problem: merged/complex footprint; main + wing sub-blocks inside footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.54956962
  lat: 43.612161029999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000aafef796282352c09ed3878961ce4540de36f8672b2352c08044132862ce45406cd73a272c2352c0e955ae015bce4540bd642d4f312352c07e8516235cce454010edbebe312352c08c59e5f857ce454090db2f9f2c2352c021a92ad956ce4540d78a91802c2352c009d7edfd57ce4540674e4d382a2352c0aa166c7e57ce45400eaac3c0292352c0ef9c1cf45bce45407a32a42f292352c0d72c3cd45bce4540aafef796282352c09ed3878961ce4540
  bbox:
  - -72.5499112
  - 43.6120254
  - -72.5493524
  - 43.6123705
publishable: false
---

# 95001258 — Johnson, Wales N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.0/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story 5x2-bay vernacular Queen Anne/Italianate house, attached 1.5-story wing/ell/former carriage barn + new one-story ell/garage (Section 7).
- Balloon frame ashlar foundation clapboard, decorative shingles/vergeboards gables, wood shingle gable roof center front peaked dormer twin brick ridge chimneys.
- Italianate porch chamfered bracketed posts scroll balustrade pedimented central entrance wrapping flank/gable. Photos viewed.

## Match decision

confident-ish (named, 6.7m, score 48.8) but footprint 812m2 merged house+wings+garage. Chosen 035c04b2-8635-4e32-b1e6-1686ae1dc02d score 48.8, dist 6.7m,
area 812.8m2, Overture height 2.4, name 'Wales N. Johnson House',
evidence ['dist 6.7m', "name-sim 0.62 'Wales N. Johnson House'"]. Anchor = footprint ring vertex-mean
(-72.54956962, 43.612161029999996), never the NRHP point [-72.54941076299997, 43.612418683000044].
Footprint problem: merged/complex footprint; main + wing sub-blocks inside footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.6m; Overture height 2.4m ML error ignored.
4. Judge gate (stage 3, HELD mean 2.0/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Queen Anne/Italianate house partitioned inside the merged L footprint (5x2-bay block with its own roof, wraparound bracketed porch with scroll balustrade and pedimented centre entrance, larger peaked dormer, decorative-shingle gable panels and vergeboard brackets, twin ridge chimneys on the house ridge); wing/carriage-barn volume distinguished in trim with a braced barn door.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
