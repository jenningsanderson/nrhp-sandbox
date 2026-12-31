---
nrhp_ref: '86003377'
name: Keya Paha County High School
state: nebraska
county: keya-paha
city: Springview
address: Off NE 12
gers_id: 8114ed81-ae80-4ae7-9483-b87b76b7f270
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; footprint ~2.5x documented, may merge expansion
lon: -99.74703476
lat: 42.8255527
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003377
sculpt: sculpt.py
anchor:
  lon: -99.74703476
  lat: 42.8255527
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005c4535dbcbef58c0ed331df0af6945403b9ee0acd2ef58c0f96b0d00b06945404ddbbfb2d2ef58c026732cefaa694540fa415da4d0ef58c0a9f523eaaa69454024c10aa6d0ef58c009d68228a9694540e4367579ceef58c08c587a23a9694540f0575c77ceef58c0a3c222d0aa6945406e8214e1cbef58c0918543caaa6945405c4535dbcbef58c0ed331df0af694540
  bbox:
  - -99.747235
  - 42.8254742
  - -99.7468174
  - 42.8256836
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; footprint ~2.5x documented, may merge expansion
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: 5c82eef6-3162-4b5c-b3f2-76d2673d9d67
  rejudge_agent: 32811b28-8eb3-417c-b451-d432d8a4008b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003377 — Keya Paha County High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence

1915 one-story vernacular frame school, stucco covering, hipped roof with gabled entry wing; original ~40x50 ft entry west, 1929 addition ~20x40 ft on west with new entry on south facade, small gabled extension post-1930 on south; paired strip-like double-hung windows; south facade pedimented gablet pierced by oculus, original double-door entry with fanlight under newer entry wing; closed 1965, historical-society museum. Photos 1 (south+west) and 3 viewed.

## Match decision

Chosen score 90.0, dist 0.0 m point-in-footprint, area 652.4 m2, shape = main block + south entry-wing protrusion matching nomination. Reject named 2664 m2 modern school 129 m NE (name-sim but wrong era/scale). Overture height 6.59 m.
Chosen GERS `8114ed81-ae80-4ae7-9483-b87b76b7f270` v2, score 90.0, dist 0.0 m,
area 652.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-99.74703476, 42.82555270), never the NRHP point
(-99.74702074199996, 42.82556548000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.1×23.1 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 4.3 m / total 6.9 m (stage-5; was 4.9/7.9) from nomination form, story count and
photo proportion. Wall [0.88, 0.84, 0.75, 1], roof [0.38, 0.35, 0.32, 1], accent [0.35, 0.36, 0.38, 1], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Stage 5 fix

Judge largest discrepancy: footprint/model ~2.5x documented plan (652.4 m2, 34.1x23.1 m, entry wing 10.8x5.7 m vs ~40x50 ft + 1929 ~20x40 ft). Fix: main block rescaled to documented ~21.3x12.2 m (70x40 ft combined) and entry wing to ~6.8x4.0 m, anchored to footprint south main edge and entry-wing centre; excess footprint left unmodelled as later/merged mass. Eave/total lowered 4.9/7.9 m -> 4.3/6.9 m (Overture height 6.59 m) so roof no longer dominates. Window counts scaled down with facade; fanlight arch added over double door per Section 7. Regression: no new features beyond documented fanlight; strictly smaller/simpler than stage-3. Footprint source remains too-big -- flagged for re-judge.

## Judge reviews

# Judge — 86003377

Scores: 2/3/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: footprint/model scale is ~2.5x documented plan: 652.4 m2, 34.1x23.1 m bbox and 10.8x5.7 m entry wing versus original ~40x50 ft + 1929 ~20x40 ft (~260 m2) + small gabled extension
footprintProblem: too-big

Independent judge ne1-0 (did not sculpt). Evidence: Section 7 + Photos 1/3; render-86003377.png. Identity flag: point-in-footprint (score 90) but scale contradicts nomination — identity/scale held; named 2664 m2 modern school correctly rejected, yet chosen footprint may merge later expansion/adjacent mass.
Massing/roof: one-story hipped roof + gabled south entry wing form is right, proportions overscale and roof dominates low walls. Openings: paired strip-like south windows, regular N/E/W windows, entry door/windows. Features: pedimented gablet trim + oculus disc, steps, chimney present; fanlight double door not distinct. Materials: stucco palette correct. Footprint: too-big as above, footprint fit fails pass bar.
Regression/detail: windows regular; oculus/gablet silhouette present, no spire/signage invented. Fix: re-verify footprint against documented dimensions/photos and split/model only historic school mass, or document post-nomination expansion.

## Re-judge (stage-5 fix, independent, did not sculpt/fix)
Final scores: 3/2/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: source footprint remains too-big (~652.4 m2 vs documented ~260 m2 historic plan); rescaled model now sits inside it with excess north/east/west unmodelled and placement/anchor unverified against the merged footprint
footprintProblem: too-big

Evidence: Section 7 + Photos 1/3 in cache-ne1-0, render-86003377-stage5.png (=candidate, hash-verified). Fix verified: main block rescaled to documented ~21.3x12.2 m, entry wing ~6.8x4.0 m, eave/total lowered to 4.3/6.9 m, fanlight added over double door; hipped roof + gabled south entry wing + oculus/gablet trim + chimney (Photo 3) present, stucco palette correct. Openings regressed in density: only 4 wide south windows vs Photo 1's dense paired strip-like fenestration (~10+ narrow units) and basement windows absent; oculus reads tiny, small post-1930 gabled south extension not distinct.
Regression/detail: smaller/simpler than stage-3, windows regular, no invented spire/signage, fanlight documented — but window-count scale-down overshot into under-fenestration vs photos. Footprint fit 2 and openings 2 fail pass bar; identity point-in (score 90) yet scale/placement held.
