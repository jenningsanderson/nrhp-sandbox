---
nrhp_ref: '99000415'
name: Lilyquist--Christianson Building
state: idaho
county: ada
city: Kuna
address: 459 W. Third St.
gers_id: 6b818102-32e0-4ccb-a178-4c4e889467ef
overture_version: 2
status: held
held_reason: held pending review
lon: -116.41882163636365
lat: 43.49039903636364
eave_height_m: 7.8
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000415
sculpt: sculpt.py
anchor:
  lon: -116.41882163636365
  lat: 43.49039903636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000005f29cb10c71a5dc0ddb243fcc3be4540eeb5a0f7c61a5dc0a439b2f2cbbe45404f5df92ccf1a5dc0569c6a2dccbe4540ef54c03dcf1a5dc09a27d714c8be45404e9f7829d01a5dc09422e81ec8be454077d66ebbd01a5dc03a1f9e25c8be4540a75a0bb3d01a5dc0274c18cdcabe4540344b02d4d41a5dc0693ba6eecabe4540a5be2cedd41a5dc01fd61bb5c2be454018ce35ccd01a5dc0dee68d93c2be45404852d2c3d01a5dc0fa97a432c5be45400ddefc2bd01a5dc0a799492fc5be4540c0d02346cf1a5dc02a1c412ac5be4540a88e554acf1a5dc08a58c4b0c3be454026e4839ecd1a5dc0badc60a8c3be45400ea2b5a2cd1a5dc03defc682c2be454050c58d5bcc1a5dc06d73637ac2be454050c58d5bcc1a5dc0e4a3c519c3be454015e126a3ca1a5dc013286211c3be4540e65c8aabca1a5dc03866d993c0be45401cec4d0cc91a5dc068ea758bc0be454064b2b8ffc81a5dc07eaa0a0dc4be45405f29cb10c71a5dc0ddb243fcc3be4540
  bbox:
  - -116.419246
  - 43.490251
  - -116.418394
  - 43.490606
publishable: false
footprint_problem: one-of-several
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000415 — Lilyquist--Christianson Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical, hash-verified).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story red pressed-brick commercial block, flat parapet roof, recessed centre-entry storefront with paired glazed doors, transoms, flanking display windows between unadorned brick piers, three identical second-story windows, intricate corbelled brick cornice with end brackets and metal cap, west side two upper windows partly obscured by enclosed stair projection, small cinder-block rear addition. Photos: north front, oblique, rear alley.
Quoted: "abutted by single-story commercial structures on both sides" / "recessed center-entry commercial storefront" / "second story of the main elevation features three identical window openings" / "intricate brick cornice which features a row of raised corbeled, decorative brick" / "small non-historic addition attached to the rear ... constructed of cinder block".

## Match decision

Point-in merged commercial-row outline; NRHP point falls in the 8.2 m segment u16.3..24.5, modelled inset with the merged remainder demoted to plinth. Abutting one-story neighbours are the rest of the outline.
Chosen GERS 6b818102-32e0-4ccb-a178-4c4e889467ef v2 score 90.0 dist 0.0 m, area 1899 m2.
Anchor = footprint ring vertex-mean (-116.41882163636365, 43.49039903636364), never the NRHP point [-116.41858612299995, 43.49042736900003].
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted 0.35 m plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], pale frames, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/steps, dormers as documented;
   lettering not modelled. Two-tone split kept where documented materials change.

Heights eave 7.8 m / total 8.3 m. Eave 7.8 m / total 8.3 m (parapet cap) from two-story storefront form and photo proportion.
Wall [0.54, 0.3, 0.22, 1], roof [0.48, 0.46, 0.44, 1], accent [0.10, 0.14, 0.18, 1], texture brick;
wall baseColorFactor left white/absent so the texture carries the colour.
Gaps: Merged row outline (1,899 m2) contains abutting neighbours; the 8.2 m segment containing the NRHP point is modelled and the remainder demoted to a 0.35 m ground-tone plinth. Main-block depth and rear-addition size estimated from photos; upper windows were plywood-covered at nomination, modelled as plain dark sash. Mapillary not used.

## Judge reviews

# Judge — 99000415 Lilyquist--Christianson Building (stage-3)
Scores: M4/O4/F3.5/Mat4/FP2.5 = 3.60
Verdict: HELD
Largest discrepancy: Merged-row plinth dominates: the 8.0x24.8 m building (~198 m2) sits on a 1,899 m2 demoted slab, a ~9.6x inset/plinth ratio over the 8x cap, so the model reads as a small block on a huge grey plate in plan/iso.
footprintProblem: one-of-several
Evidence
- Candidate byte-identical to rounds/stage-3.gltf (sha256 63aa177aac99, 6,248 tris); z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS Section 7 + Photos: two-story red pressed-brick commercial block abutted both sides, flat parapet roof, recessed centre-entry storefront with paired glazed doors/transoms/flanking display windows between brick piers, three identical second-story windows, corbelled brick cornice with end brackets and metal cap, west side two upper windows partly obscured by enclosed stair projection, small cinder-block rear addition — storefront, three upper windows, cornice band, west windows/stair and grey rear addition all render; east side correctly blank.
- Match: point-in merged commercial-row outline, NRHP point in the 8.2 m segment modelled; one-of-several itself is not a cap, but inset/plinth ratio ~9.6x caps the verdict and FP<3 fails the PASS gate — HELD despite mean 3.60.
- Rendered colour: dark red brick texture and grey cinder-block addition convincing; cornice corbelling token band. Eave 7.8/total 8.3 m plausible; building itself well formed, slab is the problem.

## Re-judge (stage-5)
Final scores: M4/O4/F3/Mat4/FP3 = 3.60
Verdict: PASS
Largest discrepancy: Corbelled cornice reads as a plain band with weak dentils and no clear end brackets; merged-row segment depth/rear addition are estimated and abutting neighbours are omitted.
footprintProblem: one-of-several
Evidence
- Independent re-judge, fixer self-scores ignored. Candidate byte-identical to rounds/stage-5.gltf (sha256 db43a2bf94b9, 4,080 tris); own z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS text/photos: two-story red pressed-brick block, recessed centre-entry storefront with paired doors/transoms/flanking display windows with mullions, three identical second-story windows, flat parapet, west upper windows, small rear cinder-block addition — all present, brick texture carries the facade.
- Match: point-in merged commercial-row outline (1,899 m2), modelled 8.2 m segment containing the NRHP point; plinth now tight-clipped (~10.2x34.7 m bounds, ~1.4x upper-bound ratio vs modelled building+addition, well under the plinth-ratio cap). One-of-several does not cap; mean >=3.5, no category <3, FP>=3.
