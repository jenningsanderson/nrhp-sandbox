---
nrhp_ref: '83003232'
name: Royalton Mill Complex
state: vermont
county: Windsor
city: South Royalton
address: N of South Royalton on Town Rd. 12
gers_id: 6e9d9e44-2da9-461a-b87b-a156c7dd446a
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Invented duplex
  cupola removed to a separately legible barn, Cape partitioned to 38ft, duplex entrances/kneewall/hoods
  added, no regression; still held: three buildings remain fused in one merged footprint, foundation/kneewall
  is a red band, sash rust-brown.'
lon: -72.51510634545456
lat: 43.83178920909091
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003232
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Invented duplex
    cupola removed to a separately legible barn, Cape partitioned to 38ft, duplex entrances/kneewall/hoods
    added, no regression; still held: three buildings remain fused in one merged footprint, foundation/kneewall
    is a red band, sash rust-brown.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: complex footprint; duplex principal + Cape sub-block modelled, barn simplified, flagged
sculpt: sculpt.py
anchor:
  lon: -72.51510634545456
  lat: 43.83178920909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000b2a1f6b6f42052c04bfb8b4578ea45402f08f6a9f42052c00f67d9ee79ea4540d571a197f62052c0505667107aea454069705b5bf82052c03f479a2e7aea45401ca50172f82052c07b6bbb6477ea4540f70a66a7fa2052c03ad8518b77ea45405025b9b2fa2052c0f978324976ea4540f816d68df72052c0c493821376ea45409ffc8282f72052c07033cb5477ea4540b125f5aff62052c08d7a884677ea4540828a4fa6f62052c0f82a436678ea4540b2a1f6b6f42052c04bfb8b4578ea4540
  bbox:
  - -72.5153014
  - 43.8317284
  - -72.5149331
  - 43.8318537
publishable: false
---

# 83003232 — Royalton Mill Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.3/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Royalton Mill Complex: Cape millhouse 1780-81 38x26ft 1.5-story five-bay central chimney; c.1875/1840 duplex tenant house 2.5-story wood frame nearest road; c.1880 barn (Section 7).
- Duplex five-bay facade high kneewall two entrances, gable roof cupola louvered vents (barn description in OCR).
- Collapsed mill/dams north outside boundaries, not modelled. Photos viewed.

## Match decision

confident-ish (nearest 3.6m, score 36.4); footprint merges duplex+millhouse/barn. Chosen 6e9d9e44-2da9-461a-b87b-a156c7dd446a score 36.4, dist 3.6m,
area 201.4m2, Overture height None, name None,
evidence ['dist 3.6m']. Anchor = footprint ring vertex-mean
(-72.51510634545456, 43.83178920909091), never the NRHP point [-72.51520220499998, 43.83186212700008].
Footprint problem: complex footprint; duplex principal + Cape sub-block modelled, barn simplified, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m duplex; no Overture height.
4. Judge gate (stage 3, HELD mean 2.3/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Invented duplex cupola removed and rebuilt as the barn's louvered cupola on a separately legible barn segment; Cape millhouse partitioned to its documented 38 ft length with central chimney and centre entrance, duplex given its two entrances, high kneewall foundation and entrance hoods, separation between the three buildings marked with partitions and a lower connector roof.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
