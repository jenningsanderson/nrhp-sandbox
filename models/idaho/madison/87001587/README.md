---
nrhp_ref: '87001587'
name: Madison County Courthouse
state: idaho
county: madison
city: Rexburg
address: E. Main St.
gers_id: 16f4fdf8-9ba8-4ff0-9436-d9933a70d6db
overture_version: 2
status: held
lon: -111.778720233
lat: 43.826454278
eave_height_m: 8.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001587
sculpt: sculpt.py
anchor:
  lon: -111.778720233
  lat: 43.826454278
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000021d73cfdd6f15bc0368bbc51d0e94540ca8f53cfddf15bc01e49ee55d0e9454029af95d0ddf15bc045eff906cbe945403618343eddf15bc045eff906cbe9454000789f3eddf15bc0ffec478ac8e9454055e4c6e3d8f15bc040aec387c8e94540eaa39de4d8f15bc0596c938ac6e9454080249122d7f15bc02fede588c6e945404a84fc22d7f15bc00732f1fdc3e94540469feaebd4f15bc072721afdc3e9454010ff55ecd4f15bc031f9556fc3e945406b0b7492d2f15bc0077aa86dc3e945406b0b7492d2f15bc0fbf900eec3e94540c573b680d0f15bc0d17a53ecc3e9454072755b7dd0f15bc0a3c3e85ecce94540a79f26e9d0f15bc0a3c3e85ecce945407d2079e7d0f15bc0d163ef20d1e9454021d73cfdd6f15bc0b9212125d1e9454021d73cfdd6f15bc0368bbc51d0e94540
  bbox:
  - -111.7791635
  - 43.8262765
  - -111.7783502
  - 43.8266951
publishable: false
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001587 — Madison County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story courthouse rectangular + one-story west/rear addition set back, seven-bay front outset entrance, buff pressed brick, concrete foundation flat roof, balustraded entrance, pilasters terra-cotta Corinthian capitals, terra-cotta molding, attic grilled vents denticulated cornice. Photo from southeast.

## Match decision

Chosen top candidate 16f4fdf8 named 'Madison County Courthouse' (2327.7 m2, 13.2 m) on E Main St: this is the historic courthouse merged with later county expansion, not a separate modern complex - the sculptor's rejection rested on the buggy 124.9 m distance. Historic seven-bay two-story block modelled at 34.0x22.0 m in the south/front (E Main) portion, offset within the merged envelope, west/rear one-story addition kept; expansion envelope left empty. Rejected 12eba745 (288.2 m2, 19.2 m, north fragment) and named Sheriff/Administration buildings. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `16f4fdf8-9ba8-4ff0-9436-d9933a70d6db` v2, score 51.8, dist 13.2 m, area 2327.7 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-111.778720233, 43.826454278), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.0x22.0 m block on footprint axes (u at 180°, front at +v, centre offset OU=-12.0 OV=8.7 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 10.0 m from nomination form and
photo proportion. Palette wall [0.78, 0.66, 0.5, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: flat parapeted roof with parapet cap and denticulated cornice; regular seven-bay front with attic vents and outset pilasters with capitals between every bay; balustraded outset entrance entablature on columns with side rails; one-storey west/rear addition moved outside the main block as a separate set-back mass (previously hidden inside it); regular windows all elevations. Openings offset outward from model centre. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Historic block at evidence width (34→27 m) in merged envelope; centred projecting entrance bay with columns and balustraded entablature; parapet + inset hip replaces plain slab; seven-bay dark front, stronger pilasters; addition demoted. Merged cap stands. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 87001587 Madison County Courthouse (madison, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 2/2/2/3/3 = 2.4
Verdict: HELD
Largest discrepancy: Hipped slab roof over the whole 22.5x31.0 m block replaces flat parapeted roof and distinct one-story addition; seven-bay front is sparse/irregular
footprintProblem: unsure-match

Photo: two-story buff pressed-brick courthouse, seven-bay front, outset balustraded entrance, pilasters with terra-cotta Corinthian capitals, denticulated cornice, attic vents. Model pilasters/cornice weak, windows star-mullioned and uneven, entrance not legible; assumptive footprint (11.8 m, 627 m2) vs named modern complex correctly rejected but unverified. Fix: flat roof/parapet, regular seven bays, entrance balustrade, separate addition massing.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Flat parapet, pilasters and separate addition restored, but seven-bay front/centred balustraded entrance not legible as a centred front; roof is a plain slab
footprintProblem: merged (name-verified courthouse+expansion envelope, historic block in front portion)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Centred balustraded entrance and pilasters improved, but seven-bay front still not legible as centred front and sides blank in merged courthouse+expansion envelope
footprintProblem: merged
