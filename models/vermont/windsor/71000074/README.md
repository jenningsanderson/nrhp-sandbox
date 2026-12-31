---
nrhp_ref: '71000074'
name: Eureka Schoolhouse
state: vermont
county: Windsor
city: Goulds Mill
address: Carleston Rd.
gers_id: 609c49bc-f198-44b9-858f-000f2bd686ea
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stage-5 fix verified:
  chimney rebuilt attached at rear corner from the ground (no floating stack), walls darkened to rough
  boards scored as stone, front door-left plus two large sash. Still held: oversize footprint vs documented
  20x25ft inflates the hip roof, chimney cap pale/oversized, reassigned identity flagged.'
lon: -72.447857825
lat: 43.270129775
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000074
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stage-5 fix verified:
    chimney rebuilt attached at rear corner from the ground (no floating stack), walls darkened to rough
    boards scored as stone, front door-left plus two large sash. Still held: oversize footprint vs documented
    20x25ft inflates the hip roof, chimney cap pale/oversized, reassigned identity flagged.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: assumptive-flagged reassignment but name+coords exact; footprint 8.8x8.2m vs documented
  7.6x6.1m, flagged
sculpt: sculpt.py
anchor:
  lon: -72.447857825
  lat: 43.270129775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074475a85a81c52c055a3570394a245402c64ae0caa1c52c0fb3db14e95a245406d3997e2aa1c52c0e449d23593a24540ebbcd75aa91c52c0d36e4feb91a2454074475a85a81c52c055a3570394a24540
  bbox:
  - -72.44793
  - 43.2700781
  - -72.4477857
  - 43.2701815
publishable: false
---

# 71000074 — Eureka Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1785 one-room schoolhouse, single story hand-hewn timber, wood shingle/hipped pyramid roof, rough-cut boards scored to resemble cut stone (Section 7 + VT Historic Sites).
- Front facade three bays, entrance left bay, large sash windows other two; brick chimney rear right corner; 20x25ft per SAH.
- Dismantled 1958, reassembled 1968 at present Charlestown Rd site. Photos viewed.

## Match decision

reassigned from Overture extract: named 'Eureka Schoolhouse' 609c49bc at 43.27013,-72.44786; NRHP point c.300m west erroneous, candidate list missed it. Chosen 609c49bc-f198-44b9-858f-000f2bd686ea score 0.0, dist Nonem,
area 71.5m2, Overture height 5.4, name 'Eureka Schoolhouse',
evidence ['reassigned from Overture extract at corrected coordinates; NRHP point erroneous']. Anchor = footprint ring vertex-mean
(-72.447857825, 43.270129775), never the NRHP point [-72.45166829299995, 43.27029542300005].
Footprint problem: assumptive-flagged reassignment but name+coords exact; footprint 8.8x8.2m vs documented 7.6x6.1m, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.2m/hip top 5.6m; Overture height 5.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2, footprint_fit 2).
Largest discrepancy: Chimney floats detached beside the roof in two azimuths; walls tan/smooth instead of rough boards scored as stone (photo dark), footprint oversize vs documented 20x25ft, reassigned identity flagged.

Stage-5 changes, addressing that discrepancy first: chimney rebuilt attached at the rear right corner from the ground (no floating stack), walls darkened to rough boards scored as stone with vertical joints and base course, front reduced to door-left plus two large sash. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
