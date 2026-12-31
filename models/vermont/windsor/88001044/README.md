---
nrhp_ref: '88001044'
name: Juniper Hill Farm--Maxwell Evarts House
state: vermont
county: Windsor
city: Windsor
address: Juniper Hill Rd.
gers_id: 02eb4ee3-36ee-4ec5-ae91-34ebf1a8ac01
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Two-story central
  portico with paired columns/balcony/pediment, dormers, screened and Queen Anne ell porches and raised
  chimneys added, no regression; still held: mansion plus twin ells remain three huge hip blocks, screened
  porch is brown slabs, portico small vs photo.'
lon: -72.39475903846154
lat: 43.49230052923077
eave_height_m: 8.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001044
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Two-story central
    portico with paired columns/balcony/pediment, dormers, screened and Queen Anne ell porches and raised
    chimneys added, no regression; still held: mansion plus twin ells remain three huge hip blocks, screened
    porch is brown slabs, portico small vs photo.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2
footprint_problem: merged footprint mansion+ells (+possible appendages); three sub-blocks modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.39475903846154
  lat: 43.49230052923077
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000420000008c643497401952c040e31d3b03bf45404470b77f401952c0fe63213a04bf45403e54bf77401952c09eb70c9304bf4540cde0945e401952c027af84a405bf45408c08104f401952c02c9ace4e06bf4540f71a272a401952c091cfd0e407bf45406e934039401952c0e4cd2be807bf45408c1f1961401952c0490966f107bf45402c45f295401952c00243fbfd07bf4540629dcf25411952c04332891f08bf4540d988168f411952c020e6dc3708bf45403d659016421952c0a296e65608bf45407f6b274a421952c00391eae005bf45408ba3175a421952c08c32761d05bf4540cc7b9c69421952c02711e15f04bf454091d61874421952c0c8505fe003bf4540eaf06b7f421952c01c97715303bf45409751d1fd411952c01c97715303bf45409751d1fd411952c0e7dfd34103bf4540ba69334e431952c02ed4505903bf45404ee152df431952c028cf616303bf45401dde18a7461952c075f6df9403bf4540537eada6461952c02e3075a103bf45408997a773451952c099709ea003bf4540a1d9756f451952c099709ea003bf45409ba67455451952c099709ea003bf454006e79d54451952c08d66c0b403bf454006e79d54451952c0b7e56db603bf4540e36cdf48451952c0ecde8ac404bf4540cb13083b451952c0334399fc05bf4540a7c75b53451952c0b0c0a10106bf4540bf373c73451952c056bd570806bf45402a19a5f0451952c05cf0582206bf4540caf962ef451952c0152aee2e06bf454065be28e6451952c0dffc868906bf4540598638d6451952c07fac962a07bf4540b258d471461952c03e192d5107bf4540891e42a6461952c0f7a0b14005bf45401dc4735b471952c0214e716605bf4540e14c028a471952c0f2e9b12d03bf45401d098f91471952c0281719d302bf4540e77f03a4471952c09a48c4ef01bf4540b2f677b6471952c035f91c0e01bf4540359078c3471952c0bec8ba6e00bf4540c94f4fc4471952c09b4efc6200bf4540359078c3471952c09b4efc6200bf45406bee8dc6461952c00661133e00bf454053acbfca461952c0b9dd70c4ffbe4540b2cb01cc461952c0fa70da9dffbe454053acbfca461952c0fa70da9dffbe4540b4d771b2431952c09b0c7d66ffbe45404fa26f1c421952c0d79af749ffbe45400ecaea0c421952c0ac71361d01bf45404f8b660a421952c0418d316601bf45409751d1fd411952c09f8f32e202bf454061b13cfe411952c0ffcbb56801bf454073d712f2411952c0418d316601bf454038a85890411952c0b8d7385101bf454032474552411952c0ff9da34401bf4540cd0b0b49411952c0d61ef64201bf454002ac9f48411952c03a9caf4802bf454002ac9f48411952c0f9da334b02bf4540d974a9b6401952c0641b5d4a02bf4540a9d903ad401952c0641b5d4a02bf4540bbffd9a0401952c0d518becf02bf45408c643497401952c040e31d3b03bf4540
  bbox:
  - -72.3950053
  - 43.4921658
  - -72.3945413
  - 43.492442
publishable: false
---

# 88001044 — Juniper Hill Farm--Maxwell Evarts House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.4/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story wood-frame Colonial Revival mansion, large symmetrical hip-roof main block, twin two-story hip-roof ells rear north (Section 7).
- West library ell two-story screened porch, east service ell one-story Queen Anne porch turned posts; clapboard, 6/6 sash.
- Two-story carriage barn mirrors mansion hip roof, separate candidate, not modelled. Photos viewed.

## Match decision

confident-ish (polygon-overlap, score 37.0, 643m2 mansion+ells). Chosen 02eb4ee3-36ee-4ec5-ae91-34ebf1a8ac01 score 37.0, dist 33.0m,
area 643.2m2, Overture height 11.5, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.39475903846154, 43.49230052923077), never the NRHP point [-72.39541355885387, 43.49219085383086].
Footprint problem: merged footprint mansion+ells (+possible appendages); three sub-blocks modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.2m/hip 12.0m; Overture height 11.5m.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Full-length flat porch slab replaced by the signature two-story central portico with paired columns, balcony rail and pediment; hip-roof dormers added to the mansion, screened porch built on the west library ell and Queen Anne porch with turned posts and rails on the east service ell, chimneys raised with caps, ell partitions and foundation band marked.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
