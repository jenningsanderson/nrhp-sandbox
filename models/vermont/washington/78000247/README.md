---
nrhp_ref: '78000247'
name: Nichols House
state: vermont
county: Washington
city: East Barre
address: SW of East Barre off VT 110
gers_id: 0094e49c-aaf4-48e0-8113-5711341764ac
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Subordinate one-story
  ell, dominant 1.5-story cape, enlarged glazed west bay, removal of undocumented porch and dark clapboard
  fix the stage-3 ell-dominance discrepancy; still held because front openings/central transomed doorway
  barely read (dark slits on dark walls, a regression in legibility vs stage 3), ell front is blank vs
  photo porch, and identity is assumptive.
lon: -72.4580287
lat: 44.14955626
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000247
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Subordinate one-story
    ell, dominant 1.5-story cape, enlarged glazed west bay, removal of undocumented porch and dark clapboard
    fix the stage-3 ell-dominance discrepancy; still held because front openings/central transomed doorway
    barely read (dark slits on dark walls, a regression in legibility vs stage 3), ell front is blank
    vs photo porch, and identity is assumptive.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.0
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: weak score (27.3); plan/distance converge, flagged
sculpt: sculpt.py
anchor:
  lon: -72.4580287
  lat: 44.14955626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000030fc96ef4f1d52c02c674a462913464070c8ab18531d52c046877604261346401222cfe4511d52c0893abd9c23134640ad736781511d52c00b47eb0324134640cbee6e0a501d52c0483dfa15211346409c2853164f1d52c0b3bfa21122134640fbd1cb834f1d52c0711294ec2213464043e0ede64e1d52c012c2a38d23134640600a6a53501d52c04c169c66261346406ca4b61e4f1d52c0a4b789a42713464030fc96ef4f1d52c02c674a4629134640
  bbox:
  - -72.4581968
  - 44.1494472
  - -72.4579408
  - 44.1496971
publishable: false
---

# 78000247 — Nichols House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.2, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Nichols House: 1.5-story clapboarded rectangular post-and-beam cape, wood shingle gable roof, central brick chimney, three bays across elevations, central south doorway with multi-paned transom, granite step (nomination description).
- Large projecting bay on west elevation c.1879; one-story frame ell east c.1880 with gable roof projecting as shallow front porch, small brick chimney.
- 1/1 windows painted to imitate 12/12. Footprint L-plan matches main block + ell.

## Match decision

reassigned-assumptive: nearest footprint 0094e49c at 12.7m, L-plan matching house+ell; no closer candidate. Chosen 0094e49c-aaf4-48e0-8113-5711341764ac score 27.3, dist 12.7m,
area 269.3m2, Overture height 6.6, name None,
evidence ['dist 12.7m']. Anchor = footprint ring vertex-mean
(-72.4580287, 44.14955626), never the NRHP point [-72.45813977699999, 44.14976811500003].
Footprint problem: weak score (27.3); plan/distance converge, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.2m/ridge 7.0m from 1.5 stories; Overture height 6.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Ell rescaled to a subordinate one-story block and the 1.5-story cape restored as the dominant mass; undocumented porch canopy/posts removed, projecting west bay enlarged with windows, central transomed doorway and granite step added, walls corrected to the dark clapboard in the photo, regular 3-bay rhythm. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 129431, sha256 3a6acdcfad9e259981b2f6b331659f706037f162a050f6eb0d26680ce9baef06.
