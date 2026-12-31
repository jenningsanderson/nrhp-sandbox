---
nrhp_ref: '80004597'
name: Theatre-By-the-Sea
state: rhode-island
county: Washington
city: South Kingstown
address: Card Ponds Rd.
gers_id: 05d54783-c165-4a70-9545-c9146396c988
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.56286032
lat: 41.37711046
eave_height_m: 7.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004597
sculpt: sculpt.py
anchor:
  lon: -71.56286032
  lat: 41.37711046
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000c9c6287403e451c01b50caff3fb04440f2fd1e0604e451c075ecfbcb49b0444028e3ce3b04e451c03a306fc449b0444027fad74d04e451c0ebd4a6fb4ab04440aaaae16c04e451c0031775f74ab04440b0c6d97404e451c0b0d062844bb044409206b7b505e451c09e65715a4bb04440c28a53ad05e451c0f2ab83cd4ab044400f0ef62606e451c0e67393bd4ab04440211dc30806e451c0043752b648b04440152aee2e06e451c087b949b148b0444050734ddc05e451c0eabfbd2143b04440665e58480ae451c0024a438d42b04440dd7a4d0f0ae451c0e0f599b33eb04440f01c250a08e451c0f8938cf73eb04440ccb96f1008e451c0219d70653fb0444074a5547806e451c05782209b3fb04440c78ca66906e451c00442469b3eb0444033d6a31504e451c0811b73e83eb04440e0ee512404e451c0681b24e93fb04440c9c6287403e451c01b50caff3fb04440
  bbox:
  - -71.5631276
  - 41.3769106
  - -71.5627108
  - 41.3773046
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 1b0786b8-22cf-4794-8bd7-2961e7eed280
  rejudge_agent: 594b5d35-f0c6-49a5-ab82-d58d58f87b50
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004597 — Theatre-By-the-Sea

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-80004597.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Complex of weathered-shingle buildings, barn-red trim: theatre (converted barn, expanded), workshop, costume shed, inn, ranch office; modelled building is the theatre only, other complex buildings flagged not modelled.
- Theatre: long shingled gable-roofed structure, open wrap-around porch front/road side, doors and dormer windows on each flank, huge rectangular proscenium/fly 'box' 50 ft tall attached at rear offset west (tan masonite squares), box office/lavatories flanking main double-leaf entrance; auditorium 55x110 ft. Photos viewed: theatre from west (lobby left, auditorium middle, box right) and rear box elevation.

## Match decision

Candidate 05d54783 score 8.5, dist 31.5 m, area ~730 m2, height 6.78 m, L-shaped footprint at published theatre location 41.377078,-71.562806 (364 Cards Pond Rd) converging with long auditorium+fly box; reassigned/assumptive, held. Rejected 7fdc4c03 east (214.8 m2) and e49bd0c3 southwest (573.6 m2, inn/other complex building). Partial-complex: inn/workshop/costume shed/office not modelled.
Chosen GERS 05d54783-c165-4a70-9545-c9146396c988 (Overture version 2, area 745.2 m2,
height 6.777017116546631, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.56286032, 41.37711046), never the NRHP
point (-71.56232682499996, 41.376957925000056). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.0 m /
   total 15.2 m from documented storeys/form and photos
   (Overture height: 6.777017116546631).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Fly box flattened (hipped cap removed), tan masonite cladding with rear joints, rear vent/louvre and roof vent added.
- Front rebuilt as open wrap-around porch (front + west return, barn-red posts/fascia, deck/steps) with clear central double-leaf entrance flanked by box-office/lavatory volumes.
- Flank doors and dormer windows enlarged to documented series on each flank (west flank openings were previously offset inside; outward reference set to auditorium centre).
- Weathered-shingle walls with barn-red trim throughout. Judge fix 5 (verify L-shaped footprint identity) NOT applied from cache alone; remains held.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31, second fix iteration; neither sculptor, judge, nor stage-5 fixer)

- Wrap porch attached to lobby and auditorium: deck and porch roof now run into both volumes (east end reaches the auditorium south wall), ledger beams on the lobby front and auditorium south wall, tie beams from every outer post to the wall, and wall pilasters at each post; east return fascia added. Porch no longer renders as a detached pavilion.
- Flank windows enlarged. Colours/panelization/offsets, FOOTPRINTS/GERS/anchor unchanged; identity flag (one-of-several/partial-complex) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-9 fix (2026-12-31, final fix iteration; neither sculptor nor judge)

- Porch/lobby tied into the auditorium: porch roof rebuilt as one continuous plane with the lobby south slope (3.68 m at the porch edge rising to the auditorium south wall), running east across the auditorium south gable to u=8.0 with panelised bays and no solid end cheek; one continuous barn-red fascia along the whole porch front and its east return into the auditorium wall, and the lobby eaves-trim line carried onto the auditorium south and west walls at the same height.
- One shared deck from the west return across the lobby front to the auditorium, posts continuing the same 2.6 m module east (-0.4, 2.2, 4.8, 7.4) with tie beams/wall pilasters, continuous deck-edge trim, and a second flight of steps in the easternmost bay aligned with the entrance steps. Colours/panelization, FOOTPRINTS/GERS/anchor unchanged; identity flag (one-of-several/partial-complex) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 80004597 Theatre-By-the-Sea (Rhode Island, Washington County, tranche W5)

Final scores: 3.5/2.5/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: The long auditorium and 50-ft fly box are recognisable, but the wrap-around porch entrance, flank doors/dormers and barn-red trim that identify the theatre front are weak or missing.
footprintProblem: one-of-several

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 3.5/5: Long gable-roofed auditorium with huge rectangular proscenium/fly box at the rear offset west matches Section 7 and Photo 2 caption (lobby left, auditorium middle, box right); total height 15.2 m matches the 50-ft box, though the box gets an unnecessary hipped cap and the lobby/porch block looks detached.
- Openings 2.5/5: Flank windows are small and sparse and dormers token-sized versus the documented series of doors and dormer windows on each flank; main double-leaf entrance flanked by box office/lavatories does not read.
- Features 3/5: Porch posts, dormers and fly box are present, but the open wrap-around porch on the front/road side is fragmentary.
- Materials 3/5: Tan fly box correctly echoes tan masonite squares; auditorium walls are beige rather than weathered shingle and barn-red trim is absent.
- Footprint 2.5/5: Reassigned/assumptive, partial-complex per README: theatre only, inn/workshop/costume shed/office unmodelled, candidate score low.

## Regression / detail pass

Dormers regularised into identical tiny units; fly-box flat top given a hipped cap (silhouette addition not in photos). Porch over-fragmented into separate posts/roof pieces.

## Concrete fixes

1. Flatten the fly-box top, keep tan masonite-square cladding, and add the small rear vent/louvre seen in photos.
2. Rebuild the front as an open wrap-around porch with a clear central double-leaf entrance flanked by box office/lavatory volumes.
3. Enlarge flank doors and dormer windows to the documented series on each flank.
4. Apply weathered-shingle walls with barn-red trim throughout.
5. Verify the reassigned L-shaped footprint is the theatre and not another complex building; keep one-of-several until then.

## Independent re-judge — stage-5
Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: The wrap-around porch renders as a detached pavilion separated from the auditorium, breaking the theatre-front composition.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3: long gable auditorium and huge flat-topped 50-ft fly box offset at rear match Section 7/photos, but porch volume sits detached in the foreground. Openings 3: central double-leaf entrance, flank doors and dormer series present yet small/sparse against the long flanks. Features 3: porch posts/fascia, box-office/lavatory volumes and fly-box venting suggested; porch-to-lobby connection not legible. Materials 3: weathered-shingle tones with barn-red trim and tan masonite fly box broadly right, surfaces flat. Footprint 2.5: L-shaped reassigned/assumptive footprint, inn/workshop/costume shed/office unmodelled (one-of-several). Fly-box flattening improves on stage-3, but porch detachment is a regression in readability.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: The porch/lobby volume in the foreground still reads as a near-detached pavilion, so the wrap-around porch-to-auditorium connection remains weak.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: long gable-roofed auditorium and huge flat-topped 50-ft fly box offset at the rear match Section 7 and the west theatre photo; the porch roof/deck now reach toward the lobby and auditorium, but a shadow gap still separates the foreground volume in this view. Openings 3: central entrance under the porch, flank doors and dormer series are present and flank windows enlarged vs stage-5, yet they remain small and sparse against the long flanks. Features 3: porch posts/fascia, box-office/lavatory volumes and fly-box venting are suggested; ledger/tie-beam attachment is not legible at render scale. Materials 3: weathered-shingle tones, barn-red trim and tan masonite fly box are broadly right, surfaces flat. Footprint 2.5: L-shaped reassigned/assumptive footprint, inn/workshop/costume shed/office unmodelled (one-of-several). Porch attachment improves on stage-5 without obvious regression, but readability and identity keep it below the bar.
Candidate hash verified equal to rounds/stage-7.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Only the theatre is modelled from a reassigned/assumptive L-shaped footprint, with the inn, workshop, costume shed and office of the complex unmodelled, so identity/completeness remain unverified.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: long gable-roofed auditorium and huge flat-topped 50-ft fly box offset at the rear match Section 7 and the west theatre photo, and the porch/lobby volume now ties into the auditorium rather than reading as a near-detached pavilion as at stage-7. Openings 3: central entrance under the porch, flank doors/windows and the dormer series on each flank are present, yet remain small and sparse against the long flanks. Features 3.5: porch connection is now legible — one continuous porch roof plane and barn-red fascia run from the west return across the lobby front into the auditorium south wall/gable, on a shared deck with posts continuing in the same module to a second flight of steps; box-office/lavatory volumes and fly-box venting are suggested. Materials 3: weathered-shingle tones, barn-red trim and tan masonite fly box are broadly right, surfaces flat. Footprint 2.5: L-shaped reassigned/assumptive footprint, inn/workshop/costume shed/office unmodelled (one-of-several). Porch-connection fix improves on stage-7 with no obvious regression, but identity/completeness and mean keep it below the bar.
Candidate hash verified equal to rounds/stage-9.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
