---
nrhp_ref: '71000073'
name: Chimney Point Tavern
state: vermont
county: Addison
city: Addison
address: VT 125
gers_id: 3f657331-0094-4dc5-b7a5-84830632f42a
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick palette/texture
  and a front/side porch are now present. Remaining: defining wraparound porch is still a thin low slab
  on stick posts with no lattice read vs the photo, merged museum-complex footprint partition remains
  inferred, frame addition/museum volumes merge, and chimneys are cream stubs.'
lon: -73.42101642857142
lat: 44.03489147142857
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000073
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick palette/texture
    and a front/side porch are now present. Remaining: defining wraparound porch is still a thin low slab
    on stick posts with no lattice read vs the photo, merged museum-complex footprint partition remains
    inferred, frame addition/museum volumes merge, and chimneys are cream stubs.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 2.5
footprint_problem: merged museum complex footprint; tavern/wing partition inferred
sculpt: sculpt.py
anchor:
  lon: -73.42101642857142
  lat: 44.03489147142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000000f4757e9ee5a52c0a334e5547c0446400103f7f2f15a52c08bf216597c0446401f61bdf6f15a52c08819750877044640b306efabf25a52c01cd94b097704464077b7578bf45a52c0db17d00b770446400056478ef45a52c0a8fc10c072044640ebe3a1efee5a52c06c4084b8720446400f4757e9ee5a52c0a334e5547c044640
  bbox:
  - -73.4211765
  - 44.034751
  - -73.420832
  - 44.0350448
publishable: false
---

# 71000073 — Chimney Point Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Chimney Point Tavern: brick construction, slate roof, two interior chimneys, original brick wing extended with mid-19th-century frame addition, exterior porch (Sec.7).
- Now Chimney Point Museum complex; footprint 668m2 merges tavern, wing/addition and museum volumes.
- Modelled as brick main block + wing/addition masses within merged footprint, partition inferred and flagged.

## Match decision

matched (named Chimney Point Museum, score 37.4, 21.4m). Chosen 3f657331-0094-4dc5-b7a5-84830632f42a score 37.4, dist 21.4m,
area 668.1m2, Overture height 8.4, name 'Chimney Point Museum',
evidence ['dist 21.4m', "name-sim 0.75 'Chimney Point Museum'"]. Anchor = footprint ring vertex-mean
(-73.42101642857142, 44.03489147142857), never the NRHP point [-73.42113920799994, 44.03455946500003].
Footprint problem: merged museum complex footprint; tavern/wing partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.6m from 2 stories; Overture height 8.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.20/5** (massing_roof 2.5,
openings_bays 2.5, features 1.5, materials_color 2,
footprint_fit 2.5). Largest discrepancy: Merged museum-complex footprint with inferred partition: brick tavern renders smooth beige, the defining wraparound exterior porch with lattice/posts in the photo is essentially absent (tiny slab), frame addition/museum volumes merge, and windows are small irregular slits.

Stage-5 changes, addressing that discrepancy first: Merged museum footprint/partition flagged. Brick palette saturated with brick texture; defining wraparound porch rebuilt along front and side with stouter posts, lattice-density rails and thick roof; frame addition separated by cornice/foundation bands; interior brick chimneys smaller/seated.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: matched (named Chimney Point Museum, score 37.4, 21.4m); footprint problem: merged museum complex footprint; tavern/wing partition inferred.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 e735f20fbfb8b3c0f4abc3b05e775315) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
