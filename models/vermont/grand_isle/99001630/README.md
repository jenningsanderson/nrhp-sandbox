---
nrhp_ref: '99001630'
name: Rutland Railroad Pumping Station
state: vermont
county: Grand Isle
city: Alburg
address: 43 Lake St.
gers_id: 32075db0-bc37-4940-81e3-2c4e3a6802f1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Pent roofs are broad
  wing-like slabs extending well beyond both gables over oversize tympana, and side windows are uniform
  high arches on both sides instead of the documented variation (west right window taller with brick infill
  above, east centre bay blank with full-length left/right windows); door diagonal panel is a plain trim
  box with no five-light transom.
footprintProblem: oversize
lon: -73.309823325
lat: 44.974811025
eave_height_m: 3.9
total_height_m: 6.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001630
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Pent roofs are
    broad wing-like slabs extending well beyond both gables over oversize tympana, and side windows are
    uniform high arches on both sides instead of the documented variation (west right window taller with
    brick infill above, east centre bay blank with full-length left/right windows); door diagonal panel
    is a plain trim box with no five-light transom.
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: d02e5bb5-10b5-4293-81a1-24e793446d77 (stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -73.309823325
  lat: 44.974811025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000821c9430d35352c0286cf58bc87c46404ce9f417d55352c0e7aa798ec87c464040c80d1ad55352c0cb5bbfaac47c4640ac9b4132d35352c0a1dc11a9c47c4640821c9430d35352c0286cf58bc87c4640
  bbox:
  - -73.3098817
  - 44.9747516
  - -73.309765
  - 44.9748705
publishable: false
---

# 99001630 — Rutland Railroad Pumping Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; independently judged HELD, mean 3.10/5,
see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4 geometry, judge gate). Stage-5 = candidate, verified
by no-argument `uv run python sculpt.py` exit 0 with candidate/stage-5 hash
match on 2026-12-30, rendered against the nomination photos, with a
regression/detail check against stage 3. **Stage-5 pending independent
re-judge; no self-score claimed.** footprintProblem: oversize

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- c.1903 vernacular 3x3-bay one-story front-gabled rectangular brick pumping station, stated approx 22x28 ft, fieldstone foundation, four-brick watertable, common-bond brick above with red-pigmented mortar.
- Standing-seam metal gable-front roof, extended eaves with visible rafter tails, pent roofs enclosing both gables; north tympanum wood shingles, south horizontal boards.
- North main facade 3 bays: entrance door left with diagonal-board panel + five-light transom; centre/right square openings approx 2.25x2.75 ft with hinged wood doors inside circular brick infill (former exhaust pipes).
- East/west facades 3 bays separated by projecting brick pilasters, high windows with granite sills and segmental brick arches, some brick/plywood infill; south facade central pilaster + one covered opening.
- Photos: plain brick industrial box, steep metal roof, circular infill patches on north front, pilastered sides.

## Match decision

Chosen 32075db0 score58.8 name-sim 1.00 'Rutland Railroad Pumping Station', 6.2m; outline 13.1x9.2m oversize vs stated 22x28ft - footprintProblem oversize, model rooted in outline. Rejected unnamed 75a9225f (9m, house south). Anchor = footprint ring vertex-mean (-73.309823325, 44.974811025),
never the NRHP point (-73.30995963799995, 44.974817388000076).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.0m (one-story front-gable, photos); Overture height 6.4m near ridge. Outline oversize vs stated 22x28ft.
4. Judge gate (stage 3, HELD mean 3.10/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Body remodelled from the oversize 13.1x9.2 m outline to the documented approx 22x28 ft (6.7x8.54 m), centred on the anchor; circular brick infill shrunk to rings around the documented 2.25x2.75 ft square openings; sloping pent roofs over shingle (north) and board (south) tympana replace the flat slabs; south central pilaster moved to the south gable; side windows raised/shortened with one bricked up; fieldstone foundation and watertable bands. Outline remains flagged oversize, anchor unverified.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
