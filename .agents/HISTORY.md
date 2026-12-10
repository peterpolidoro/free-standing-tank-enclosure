# Tank-enclosure history

The living plan as it stood on 2026-11-10, moved here unchanged when the plan
was cut down to the current state. The sections are not in date order, and the
checkboxes are not maintained: many that read as open were finished later, as
the later entries say. Commit ids and "uncommitted" notes describe the day they
were written. The current plan is .agents/PLANS.md.

---

## The plan as of 2026-11-10

## Objective

Deliver the modified enclosure with native Inventor/Vault design records,
STEP-based access through Git and open-source tools, and a primarily visual
inventory and assembly manual. The acceptable production authoring workflow
still needs to be reconciled with the manager's Inventor requirement.

## Licence and hosting (2026-11-10)

Decisions Peter made on 2026-11-10; edits are uncommitted and nothing was built.

- [x] Licence: 3-clause BSD, copyright Howard Hughes Medical Institute. `LICENSE`
  added (the same text as in `vault-cad-tools`, `mechanical-docs` and the new
  `mechanical-cad`); README has a Licence section.
- [ ] Peter to confirm the README's scope statement before it is pushed: it says
  supplier-originated component models (for example the McMaster-Carr parts under
  `references/enclosure/assets/`) are not covered by the licence and remain subject
  to their suppliers' terms. The wording is the agent's draft. Whether those
  models may be redistributed publicly at all was not assessed.
- Tools and hosting: the code-authoring and geometry-checking tools go to the new
  `mechanical-cad` repository on GitHub, which doubles as a Guix channel; the
  Codeberg repositories will move to GitHub. This repository already lives there.
- Proposed to Peter, not approved: move the generated manual packages out of
  tracked `docs/` (141 MB there; `.git` is 229 MB).

## Layout change and the physical build (2026-11-10)

Peter's plan, stated on 2026-11-10. Nothing below has started.

- This project is the test case for a new structure of STEP files and metadata.
  Peter wants the structure settled, then the enclosure re-imported from Vault
  into it; he is willing to move the current files to a branch. The proposal is
  in `mechanical-cad/docs/layout-proposal.md` (one directory per Vault file, for
  the 37 parts and the 7 assemblies; a manifest per assembly; the flattened
  `scene.json` derived under `build/`; `step/` retired; curated files under
  `assembly/` re-keyed). It is not accepted, and an earlier suggestion of the
  same day to keep the current layout is withdrawn.
- [ ] Do the conversion on a branch and leave `main` alone until the acceptance
  test in that document passes: `main` feeds the published manual through the
  Pages workflow on every push.
- Meanwhile Peter assembles the enclosure from the published phase-1 manual and
  takes notes on the documentation. Expect his corrected
  `assembly/instructions.json` and review notes; the re-render and
  `publish_manual.py` steps recorded on 2026-10-23 still apply.
- After the build: agents design new parts for the enclosure as code under
  `designs/`, Peter manufactures and checks them, and `vault-cad-tools` places
  the verified STEP files in Vault.
- Work that spans repositories runs from an agent session rooted in
  `mechanical-cad`, which holds the Linux role of the shared coordination
  directory.

## Coordinator resumed (2026-10-22T16:47:10Z)

Peter committed the project preparation work as `6dc874a` and synchronized the
shared project clone; mechanical-docs is committed at `3ab5214` with the
documentation agent now implementing the supplementary-inventory contract on top.
Tools remain clean at `0705b40`. The previous "dirty on 683c0ba" notes are historical.

- [x] Relay the authorized read-only native BOM/kit/drawing audit to Windows and
  send the documentation agent the supplementary-manifest decisions and joint ids
  (coordination messages `20261022T161838Z-linux-*`).
- [x] Windows delivered the audit (`evidence/2026-10-22-windows-native-bom-audit-01/`).
  Linux cross-checks: root parts-only view = the 37 exported parts, quantities
  equal `cad_occurrences` for all 37 (155 total); all 16 existing-scope joints
  classified (7 a2, 7 e, 2 d); no drawings exist in Vault for any version of the
  44 masters; no virtual/suppressed/excluded/reference items; coincident tank
  unresolved by CAD. Findings folded into `assembly/procurement/` (README section,
  `joint-audit.json` `native_audit`, CSV evidence and identification columns).
- [x] Windows patch `dd415d54...` (full replacement on tools 0705b40, supersedes
  f45d968e...) applies cleanly in an isolated clone; 60 portable tests pass there.
  Scene contract regression (`suppressed`/`mirrored`) acknowledged and restored.
- [ ] Integrate that patch into the Linux tools worktree after the independent
  static review; then older Inventor scripts migrate to the session helper.
- [x] Peter (2026-10-22): tank(s) and the lower-panel light box are replaced by the
  two monitors and bowls in the modified build (intent, not designer-confirmed);
  hidden bodies and outside drawings are unknown to him and stay low priority.
  Which occurrences form the light box is still unidentified.
- [x] Peter (2026-10-22): first live publication pilot = `step/AW2725Q-nominal-envelope.step`
  into `$/DATA/PROJECTS/_PROJECTS BY LAB/SCHULZE (LAB)/ENCLOSURE` (recorded in
  `vault-project.toml [publication]`). Sequence after commit/push: Linux
  `prepare-publish`; Windows (after M1-M3/P1 fixes) snapshot, plan, single live add,
  exact-byte re-download, result; Linux result ingest (to implement). No other writes.
- [ ] Vendor documentation or physical kit inspection for the eight compound
  purchased parts; physical stock count; only then a priced purchase shortlist.
- [x] Documentation delivered the supplement validator (23 fields) and the joint
  close-up mechanism on the fixture (102 tests). Linux: `assembly/procurement_manifests.py`
  converts the CSVs to `supplement.json` and the inventory stock record at staging
  time; `assembly/propose_joint_views.py` generated 16 joint views; `render.json`
  adopts the six inspection groups. Staged `.cache/manual/project-supplement-01`
  loads in mechanical-docs (20 rows, 0 stock counts, 16 joint views). Overlay for
  the documentation build: `evidence/2026-10-22-linux-supplement-mapping-01/`.
- [x] Documentation built the enclosure with the overlay (16 joint close-ups, 36/54-page
  PDFs, all checks pass); Linux adjusted the 7 views that hid the attachment, raised the
  outline budget to 600000 and added `assembly/project-notes.json` (printed note on the
  intended build change). Rebuilt twice: all 16 close-ups now show their attachment (14 with
  outlines), 36/53-page PDFs, all checks pass; `clamp_mount_to_frame` uses a frame-only list
  context. Evidence `2026-10-22-documentation-enclosure-supplement-03`; mechanical-docs 8172a92.
- [x] FIRST LIVE VAULT ADD (2026-10-22T18:23:24Z): `step/AW2725Q-nominal-envelope.step` is Vault master
  994251 / version 994252 in the project folder (953863); verified by Windows, re-checked
  on Linux, recorded in `vault-lock.json` `publications` by `import-publish-result`.
- [x] Peter (2026-10-22, later): phase 1 = enclosure without tanks/backlight; monitor, bowl and
  tank-frame design deferred. Linux added `assembly/build-scope.json`, `phase_parts_list.py`
  (`procurement/phase-1-parts.csv`: 110 phase-1, 42 conditional, 3 deferred occurrences) and
  `draft_instructions.py` -> `instructions.json` (draft modular order, validated by the loader).
  Documentation asked for build-scope support and step renders; Peter corrects the order from
  the physical build. Windows told to stop monitor placement beyond work in progress.
- [x] Peter (2026-10-22): HTML documentation becomes a GitHub Pages site like mouse-joystick-pcb.
  Added `mkdocs.yml`, `docs/index.md`, `docs/manual.md`, the outward-link hook and stylesheet from
  that project, `.github/workflows/pages.yml`, `.guix/manifest-site.scm`, `Makefile` (`site`,
  `site-serve`); built manuals are published into `docs/manual/` by `assembly/publish_manual.py`.
  `mkdocs build --strict` passes locally (mkdocs 1.6.1). Peter: enable Pages (source: GitHub
  Actions) in the repository settings; the workflow deploys on every push to main.
- [ ] Windows: placement pilot of two monitor envelopes on the lower platform in a disposable
  copy, exported for Linux review; then an adapter design document before any native
  check-in. The real monitor support, acrylic and bowl design remain undesigned.

## Session wrap-up (2026-10-22, supersedes earlier current-checkpoint notes)

Both external agents finished. Read the shared `coordination/NEXT-AGENT.md` for
full recovery paths, patch hashes, role messages and the continuation order.

- Windows delivered a full replacement patch against tools 0705b40, SHA-256
  f45d968e885f49d70b34b1d21ad2618d9fb36a71e42ef83f227d61d4e7217d51.
  It reports closure of the four cleanup/harness review cases and adds an offline
  publication planner plus a dry-run-only SDK executor. Applied/tested only in an
  isolated Linux clone (55 tests pass); full code review/integration remains.
- Windows explicitly did NOT start the native BOM/drawing/attachment audit. This
  is the next Windows priority and already within Peter's requested read-only work.
  A new runtime/task relay is needed; no new user approval for reading is implied.
- Documentation delivered six group inspection views, long-extrusion/end views,
  a 16-page draft inventory (25 with appendix) and coincident-tank finding. Fresh
  Linux tests: 84 pass, 2 FreeCAD-only tests skipped; agent reports those 2 passed
  separately. Supplementary inventory is proposed, NOT implemented.
- Wrap-up verified 15 artifact checks: 51 render image hashes, both PDF/HTML data
  packages, Windows 40 payload hashes and 37 unchanged geometry DATA sections,
  and 155 unchanged identities/placements/BOM classifications. New Windows scene
  omits the earlier suppressed/mirrored fields; retain accepted snapshot and
  review that contract difference before importing anything.
- Complete standalone HTML/PDF packages were assembled in new handoff evidence
  from checksum-matched images. Original shared manuals omitted their images;
  no re-render or changes to earlier evidence were needed.
- All local source changes remain uncommitted. Tools/shared clones remain clean;
  Windows work is preserved as its patch, project and mechanical-docs as full
  recovery patches in `evidence/2026-10-22-session-handoff-01/`.

Next: read-only native BOM/kit/attachment audit and intended tank configuration;
review/integrate Windows patch; agree supplementary inventory contract and project
mapping; adopt/review docs render overlay; reconcile physical stock and purchase
specifications. Full assembly procedure, production monitor/bowl design and live
Vault publication remain unfinished. No commits, pushes, orders or Vault writes.

## Earlier checkpoint (2026-10-22)

Previous dated sections are historical progress notes. Current bases are project
`683c0ba`, tools `0705b40`, documentation `27f9581`; Peter synchronized the shared
project clone. This session leaves new project work uncommitted and does not
modify shared Git checkouts or Vault.

- [x] Review Windows hardening-02 evidence: completed checkpoint, not a lost run.
  Full replacement patch is preserved; integration waits for focused cleanup and
  harness failure cases. Windows agent has restarted per Peter.
- [x] Verify documentation production artifacts and loader: 37 parts, 155 instances,
  17 groups, mm normalization and one basis conversion. 76 tests pass at the
  reviewed checkpoint; 12-page inventory PDF exists. Documentation agent is
  improving pictorial inventory and isolated inspection views.
- [x] Create a project-specific documentation recipe/stager with source hashes,
  independent copies, preserved stock, no implicit assembly steps, and Cycles
  outline budget. Fifteen preparation/Git/procurement checks pass against clean
  documentation commit 27f9581. Full new-config rendering has not been repeated.
- [x] Diagnose fresh-clone receipt failures: Git normalized raw CRLF metadata.
  Preserve original four JSON files with an attributes override; verify all 40
  payload hashes through both LF and CRLF-configured Git checkouts. Include the
  exact raw JSON blobs in the next commit; do not merely commit attributes.
- [x] Survey the accepted STEP geometry in FreeCAD: 479 solids, 155 placements,
  17 group bounds. Flag one pair of coincident same-part tank instances; do not
  remove either or derive purchasing quantities before native/configuration review.
- [x] Create a 37-row modeled stock worksheet and 20 candidate attachment/design
  audits. Unknown stock/required/order quantities remain blank. These complement
  the CAD inventory; they are not an approved purchase BOM.
- [ ] Windows: read-only native structured/parts-only BOM, virtual/suppressed/
  reference components and associated drawing audit, ahead of optional offline
  upload-adapter expansion after the cleanup fixes.
- [ ] Documentation: attachment close-ups and supplementary inventory contract;
  preserve kit boundaries and unknown quantities.
- [ ] Reconcile intended assembly configuration, kit contents and physical stock;
  confirm every missing hardware SKU/quantity before preparing a purchase shortlist.
- [ ] Design/review monitor supports, removal paths, acrylic interface and bowl
  rim/layout; front-to-back nominal footprint is promising but not a fit approval.
- [ ] Author and physically validate actual assembly order/tool access. Any live
  Vault write still needs a concrete destination/payload and qualified adapter.

Details: `assembly/documentation-workflow.md`, `assembly/procurement/README.md`,
`validation/2026-10-22-reference-survey.md`. Shared coordination records the two
active agent assignments and user requests. The current evidence run is
`vault-cad-exchange/evidence/2026-10-22-linux-project-preparation-01/`.

## Progress (2026-10-21)

- [x] Repository layout, STEP Git attributes, and project locator established.
- [x] Source/generated/authored ownership documented; initial empty lock established.
- [x] Resolve exact root assembly and dependency versions using authenticated Vault access
  (Windows, 2026-10-21: root file-version 991056 / master 988153 v5; 43 dependency
  versions; real path `$/DATA/PROJECTS/...`, `vault-project.toml` corrected).
- [x] Qualify Windows exports and record source/output associations (part 991092 and
  assembly 991056 exported to AP214 STEP with receipts; re-opened in Inventor; see
  `vault-cad-exchange/evidence/2026-10-21-windows-qualification-01/exports/`).
- [x] Validate both exported checksums and inspect them in Guix FreeCAD 1.1.3.
  Panel: one valid solid, matching dimensions, imported with original provenance.
  Assembly: 479 solids, all features valid, 14 top-level members; held for review.
- [x] Account for the 24-body count difference: hidden solids in eight occurrences
  of MCMASTER 47065T245. Verify all 44 native input hashes and identical STEP DATA
  between the original and stronger-provenance export.
- [x] Resolve the default-accuracy volume differences with VeryHigh measurements;
  accept the frozen 37-part reference snapshot after matching reconstruction in
  FreeCAD. See validation/2026-10-21-pilot-02-review.md. Physical/design review remains.
- [ ] Agree on a destination for a new authored STEP, publish it, and validate in Inventor.
- [ ] Verify refresh and concurrent-change behavior before importing the whole project.

## Current evidence and dependencies

The Windows report is in the shared vault-cad-tools checkout. It identifies
Vault Professional, vault ID 28, REST v2, and installed STEP job handlers. These
are capability observations, not end-to-end workflow evidence.

The Linux development session could not resolve `svault5`, including an
unsandboxed read-only probe; Linux may require a resolvable FQDN or network
configuration. Windows (2026-10-21) captured the served OpenAPI description,
authenticated with the Windows identity, resolved the root and its 43 dependency
versions (all Work in Progress, none checked out, no library files), mirrored
them into the ignored `.cache/vault-workspace/`, and exported the part and the
assembly with Inventor 2025.3. Evidence, receipts and the Windows report are in
`vault-cad-exchange/evidence/2026-10-21-windows-qualification-01/`. The import
smoke test passed on both hosts in disposable copies; Linux also verified that
43 assembly dependency records survive import and repeated imports are no-ops.
The main lock now records the earlier panel plus 37 parts in references/enclosure/. The Linux report and Windows follow-up
are in the sibling evidence run `2026-10-21-linux-validation-01`; compact results
are tracked under validation/. Tools now pass 34 tests in Guix. No publication
destination has been chosen and no Vault write has occurred. Changes are uncommitted
in the Linux checkouts; shared Git clones are unchanged.

## Manager brief and monitor reference (2026-10-21)

- The previous changes were committed by Peter: tools `163ed4c`, project `f11b2ae`;
  Linux/shared clones were synchronized before this work. Older uncommitted-status
  notes above describe the preceding validation session.
- New requirement from the manager: design work in Inventor and final records in
  Vault. Do not assume FreeCAD-to-STEP import satisfies native design authoring.
  Proposed path: scripted native Inventor features/assembly edits, STEP copies
  for open-source inspection, and dependency-aware native Vault check-in.
- [x] Inspect Peter's `aw2725q-monitor.pdf`; printed nominal dimensions, not scale
  measurements, define a stand-free monitor reference in
  `designs/reference-models/alienware-aw2725q/`.
- [x] Generate a parametric FCStd box/display plane and a closed-solid STEP
  envelope. FreeCAD 1.1.3 save/reopen, saved parameter edit/recompute, STEP validity,
  extent and volume checks pass. The model does not define actual rear contours,
  mounting holes, threads, cable/ventilation space or installation tolerances.
- [x] Share original PDF, preview, text and model/evidence outside Git at
  `/janelia/sciserv/polidorop/Repositories/vault-cad-exchange/evidence/2026-10-21-linux-monitor-reference-01/`.
- [x] Windows: inspect reference STEP and create/validate a matching native
  parameterized reference. The disposable assembly pilot and cache/input-hash
  checks now pass; targeted geometry questions remain. No production Vault write yet.
- [ ] Confirm bowl outer/rim dimensions and display coverage: six bowls arranged
  3 × 2 at 160 mm outside diameter leave only 12.93 mm of short-axis space.
- New monitor-reference files, README and this plan are uncommitted in the Linux
  project checkout only; shared clones and the reusable tools repo are unchanged.
  Manager logistics, budget/reporting details and the latest Windows handoff are
  in the shared coordination area, outside Git.

## Visual assembly documentation (2026-10-21T17:46:48Z)

- [x] Record Peter's added goal and interface/acceptance requirements in
  `assembly/README.md`: visual physical inventory, small illustrated steps, and
  matching web/PDF outputs from one source, with minimal dependence on prose.
- [x] Prepare a shared handoff for a documentation agent Peter may choose and
  notify the Windows agent to preserve part/configuration identities, every
  occurrence/transform, subassemblies and BOM classifications in future exports.
- [ ] Agree a small fixture and demonstrate a visual BOM plus a few steps using
  FreeCAD/OCCT geometry preparation, Blender renders and HTML/PDF generation.
- [ ] Reconcile the full BOM and actual stock; resolve assembly export completeness.
- [ ] Author/review prerequisites, insertion motions, tool access and in-room
  assembly constraints; validate the sequence through a physical walkthrough.
- Peter created `mechanical-docs`; its handoff, input-contract draft and synthetic
  STEP fixture are ready. No manual/website was generated or published and no
  assembly sequence has been declared feasible. Existing monitor work is preserved.

## Native pilot review (2026-10-21)

- [x] Review Windows reply `20261021T180901Z-windows-native-pilot-results.md`.
- [x] Validate the two-panel pilot STEP in FreeCAD: two valid solids, correct
  dimensions/translations and zero final overlap. Native constraint behavior is
  evidenced by Windows, not reconstructed from STEP.
- [x] Integrate reviewed scripts and compact project results in Linux checkouts;
  preserve the monitor/manual work. No commits, pushes or shared-clone changes.
- [x] Windows: qualify Linux receipt/state guards and all 11 offline receipt tests.
- [ ] Windows/Linux: export distinct part/configuration geometry and parent-relative
  occurrence/BOM metadata; use mechanical-docs' draft contract as an adapter target.
- [x] Windows: create the native named-parameter monitor fixture and show a saved
  dimension edit/recompute; imported-only geometry does not establish native authoring.
- The reference lock now includes 37 accepted part assets plus the earlier panel.
  Full monolithic STEP remains in shared evidence. No production Vault write is enabled.

## Accepted snapshot and documentation handoff (pilot 02)

- Peter committed/synchronized the prior work as tools 498279f / project 43f99b8.
- [x] Linux: verify 40 receipt payloads, root/37 part source hashes, 155 local/world
  transforms and all FreeCAD shapes; reconstruct and match all 479 solid signatures.
- [x] Import all 37 part references with provenance; repeat imports are no-ops.
- [x] Generate/save/reopen hierarchical reference FCStd under ignored .cache/;
  preserve original STEP/header units and raw metadata in the Git snapshot.
- [x] Windows: 29 native parameter checks; Linux native monitor STEP validation.
- [ ] Documentation: correct FreeCAD mm normalization, map IDs/preserve metadata,
  apply the root basis once, then load the first production example. Keep flexible
  instance groups distinct. No physical stock or assembly sequence is inferred.
- [ ] Windows: harden the prototype per-part exporter (all opened inputs including
  groups, explicit model-state handling, path/collision/unknown-unit failures).
- [ ] User/Windows: concrete publication destination and qualified STEP/native
  check-in adapter. Service mode and production assembly edits remain unqualified.
- New code, accepted part snapshot and reports are uncommitted in local CAD repos;
  shared clones and mechanical-docs were not edited by this CAD review.

- [ ] 2026-10-23 (Linux): Peter's manual review assigned to documentation (message 20261023T140613Z): A1 clipped "counted" label, A2 subassembly instance counts (4 caster, 4 panel, 4 toggle clamp, 2 tank support frame), B overview first plus exploded subassembly view with page references, C viewer GLBs, hotspots and per-subassembly pages for the site. Linux then: publish script copies site pages and viewer, mkdocs nav, strict build.
- [x] 2026-10-23 (Linux): site generator `assembly/site_pages.py` (+ `assembly/site/index.md.in`, styles, nav, Makefile `site-pages`); strict build passes; `docs/manual.md` removed in favour of the generated pages. Waiting on documentation for A (counted label, instance counts in the PDF), B (exploded view) and C (viewer GLBs + hotspots.json) to light up the viewer.
- [x] 2026-10-23 (Linux): stage-A manual package published to `docs/manual/` (counted label fixed, instance counts on subassembly pages); site pages regenerated and strict build passes. Open: B exploded view, C viewer data, phase-1 rebuild.
- [x] 2026-10-23 (Linux): `assembly/materials.json` skeleton (37 parts: 14 unknown, 23 cad_claimed) and its generator; curation by Peter; documentation appearance input and lock hash are follow-ups.
- [x] 2026-10-23 (Linux): phase-1 manual published (viewer, exploded view, draft steps); site `steps.md` and parts "This build" column; strict build passes. Documentation stages A, B, C and phase 1 are all delivered.
- [ ] After the physical build: corrected `assembly/instructions.json` (consider a third low-steps view), documentation re-render with `--reuse`, republish; decide the conditional tank support frames and name the backlight occurrences; curate `assembly/materials.json`; `build-scope.scene` -> `scene.json`.

## The monitor arms, studied and given up (2026-11-16 to 2026-12-07)

Peter tried the arm he preferred, McMaster 5537T879: the monitors fit on it
and it flexed too much, and on 2026-12-07 he gave the arms up for a rail
with two fixed mounts (.agents/PLANS.md, next work 6). The files of the two
arms and the study moved from the ignored `tmp/monitor-mounts/` to
`tmp/monitor-mounts-prev/`; where the record below says the first, read the
second. The record as it stood in the plan:

6. **The monitors' mount (Peter, 2026-11-16).**
   lie face-up, screens horizontal and parallel to the ground, under the fish
   tanks, as displays and backlights. Peter wants to try monitor arms that
   McMaster sells with STEP files: each aligned with the monitor's mounting
   holes as a sub-assembly, the sub-assembly placed in the enclosure, and the
   fit checked. He downloads the files; they stay outside the tracked tree
   (the ignored `.cache/`) until an arm is chosen. Known so far:
   - The frame is 1193.8 mm square outside and 1117.6 mm clear between its
     posts and rails, which are 38.1 mm (1.5 inch) square. The two monitors
     with their long edges side by side need about 610 by 712 mm; end to end
     they need 1219 mm and do not fit. Horizontal rails run at 405 to 443 mm
     above the frame's base on two opposite sides and at 725 to 763 mm on the
     other two; they carry the two tank support frames, whose own rails are
     25.4 mm.
   - Two candidates, McMaster 5537T879 (one gas-spring link) and 4256N11
     (two links), each with its catalogue drawing, pictures and STEP file in
     the ignored `tmp/monitor-mounts/` (Peter, 2026-11-16). Studied that day;
     pictures, the posed files, what was measured and the scripts are in
     `tmp/monitor-mounts/study-2026-11-16/`. From the drawings: both are
     listed for 12 to 24 inch monitors, and this monitor is 27 inch; neither
     drawing gives a load rating; both bolt with two M8 screws to a rail 1.5
     inch, 40 or 45 mm high or a multiple, so to the frame's 38.1 mm rails
     and not to the tank support frames' 25.4 mm rails. From the STEP files,
     14 and 34 solids, read with build123d:
     - **The plate fits the monitor.** Both have the same plate, 111.6 mm
       across, with the 75 and 100 mm patterns and holes of 5.0 and 5.3 mm.
       Mated to the monitor model by the 100 mm pattern, the four holes lie
       on the monitor's four within the kernel's precision, the plate rests
       on the pads, and nothing else of either arm touches the monitor: the
       plate goes into the recess. That rests on the recess as estimated
       (about 123 mm), which is to be measured.
     - **Face-up needs the tilt joint at a right angle.** Turned so in the
       files, each arm overlaps itself slightly at the joint (the plate's hub
       and the arm's head by under 1 cm3 in 5537T879, the clevis and the
       knuckle by 1.7 cm3 in 4256N11), which the files as delivered do not.
       So whether either reaches a full right angle is to be read from the
       catalogue or tried.
     - With the plate up and every other joint as delivered, measured from a
       rail the flange is bolted to: 5537T879 puts the screen 399 mm above
       the rail's centre line and the pattern's centre 318 mm from the rail's
       face; 4256N11 puts them at 576 mm and 509 mm.
     - **5537T879 on the two bottom side rails** (the ones along Y; the front
       has none), one arm each, halfway along: nothing interferes with any of
       the enclosure's 479 solids; each flange lies on its rail; the screens
       are 418 mm above the frame's base, 71 mm under the lower tank's
       platform; the monitors lie 136 mm apart, long edges parallel to the
       rails, both under the tank. To bring them together or nearer the
       platform the lift joint has to be posed, which was not done.
     - 4256N11 from the same rails would hold the screen at 595 mm, above
       the lower platform's underside at 489 mm, so its lift has to come down
       by more than 106 mm; not posed. It reaches further than is needed.
     - Under the upper tank no existing rail serves: an arm from below would
       pass through the lower tank and its platform.
   - In a scratch copy, two monitor models 5 mm under the lower tank's
     platform interfere with nothing (`mechanical-cad/tools/fit_check.py`).
     That height is a guess.
   **Peter on 2026-11-16: he prefers 5537T879, and holds the mount until he
   has spoken with the researcher.** Nothing more is done on it until then.
   Not said: where exactly the monitors sit; the study's position (the bottom side rails, screens 71 mm
   under the lower tank's platform, 136 mm apart) stands until he says
   otherwise.
   Open, for Peter: under which tank the monitors sit, how far under its
   platform and how far apart; whether a rail may be added for them; each
   arm's tilt range and load rating from the catalogue, against the
   monitor's weight without its stand; whether a monitor larger than the
   arms are listed for is acceptable. Then: the measurements of the
   monitor's recess, and the arms posed at their lift joints.

## The first refresh of the mirror after a change in Vault (2026-12-07)

Peter changed the assembly in Inventor and checked it in (.agents/PLANS.md, next work 6), and the mirror was
refreshed the same day: a read-only task for the Windows agent, its delivery reviewed on Linux (24 checks, none
failed; nothing was written to Vault: 4 sign-ins, 203 GET, 47 downloads), and the package imported with
`vault-cad import-snapshot` as run `2026-12-07-windows-enclosure-refresh-01`.

- Vault: the root at version 7 (file-version 999279, by way of version 6), `FREE STANDING FRAME.iam` at version
  4 (999278, by way of version 3); the other 42 files at the versions of the snapshot; three parts new, each at
  version 1 and each placed by the frame; nothing checked out; no STEP file added.
- The import: 41 directories unchanged, `tank-support-frame` rewritten in `source.json` alone (it is placed
  once now), the root and the frame updated, three parts new. 40 parts, 7 assemblies, 139 occurrences; 32
  overrides, all for the camera frame, where the snapshot had twelve more for the frame.
- Checked: `sync-status` before the import named exactly those changes; the three new parts measured, valid,
  and held against the files they were converted from; the project validates; the assembly built from the
  records is Inventor's own STEP export of version 7, 483 of 483 solids within 6.3e-11 mm.
- Against the snapshot: 7 occurrences new, 24 gone, 35 moved, none turned.

## The second refresh: the monitors on their mounting holes (2026-12-08)

Peter changed how the two monitors are constrained in `FREE STANDING FRAME.iam` and checked it in, and the
mirror was refreshed the same day: a read-only task for the Windows agent, compared with its delivery of
2026-12-07; the delivery reviewed on Linux (34 checks, none failed; nothing was written to Vault: 3 sign-ins,
186 GET, 47 downloads), and the package imported as run `2026-12-08-windows-enclosure-refresh-02`.

- Vault: the root has no new version (version 7, file-version 999279); the frame is at version 5 (999291,
  checked in 2026-12-08T13:54:33Z); the other 45 files as they were; nothing new, nothing gone, nothing checked
  out.
- The import: the frame's `assembly.json` and `source.json` and `vault-lock.json`; 46 directories unchanged;
  no part file differs, so nothing was measured again. `sync-status` before the import named the frame as
  newer in Vault and nothing else.
- What moved: the two monitors and nothing else. Each moved 5.475 mm along the enclosure's width, away from
  the middle, and turned half a turn about its own thin axis; the screens face up as before.
- Checked: the project validates; the assembly built from the records is Inventor's own STEP export of that
  state, 483 of 483 solids within 6.3e-11 mm; the fit check of the frame's seven new children has 8
  interferences where it had 26: the eighteen between the mounts' plates and screws and the monitors are
  contacts now, and the eight left are the mounts' keys in the rail. The four mounting holes of each monitor
  are on the four screws of its mount.
- The constraints, which no record here holds, were read in Inventor on the Windows side from the files of
  both days: 306 in the seven assembly documents each time, no joint, none suppressed, none unhealthy; the
  same grounded and flexible occurrences and the same degrees of freedom. Only the frame's differ (flush 78
  to 76, mate 59 to 61): for each monitor a flush of two origin planes became a mate, which is the half turn,
  and a pair of origin planes was replaced by a point of the monitor on a line of the mount, which is the
  5.475 mm. The six constraints that hold the mounts on the rail are the same.

## The third refresh: the bowl sheets over the monitors (2026-12-10)

Peter placed the bowl sheet in Inventor, built what carries it and checked in, and the mirror was refreshed the
same day: a read-only task for the Windows agent, compared with its delivery of 2026-12-08; the delivery reviewed
on Linux (36 checks, none failed; nothing was written to Vault: 5 sign-ins, 246 GET, 53 downloads), and the
package imported as run `2026-12-10-windows-enclosure-refresh-03`.

- Vault: the root at version 9 (file-version 999679, checked in 2026-12-10T14:37:21Z; version 8 between); the
  frame at version 7 (999681), the tank support frame at version 5 (999680), `TSLOT EXTRUSION 1X40.5 copy.ipt`
  at version 4 (999655) with the same shape; the other 43 files as they were; nothing checked out. Seven files
  new, all native parts: `bowls.ipt` (the bowl sheet, converted from `designs/parts/bowl-sheet/part.step`; no
  STEP file of it is in Vault), three `TANK SUPPORT` rails, and three McMaster parts (`47065T195`, `47065T236`,
  `3136N158`). One file gone from the closure: the tank. 53 files with the root, 47 before.
- The import, with `--remove-missing`, the first time a file had left: three assemblies and one part updated,
  seven parts new and measured, `references/parts/shulze-2w-353-tank` removed, 42 directories unchanged.
  `sync-status` before the import: 42 in sync, 4 newer in Vault, 7 new in Vault, 1 no longer in the closure.
  The tank's line went from `finishes.toml`, which the validator held against the project; the new parts, the
  monitor, its mount and the two brackets got finishes for the pictures.
- What changed: 29 occurrences new, 5 gone, 28 moved, none turned; 178 with the sub-assemblies, 154 before.
  Each monitor with its mount 45.974 mm towards the other; two 44 in rails of the frame and the tank support
  frame on them 39.52 mm down, so the platform lies on the screens; in the tank support frame two long rails
  on four posts, a short rail and eight `47065T195` pieces, which carry the two sheets, and the tank out; in
  the frame four `3136N158` plates for four `47065T271` extrusions.
- Checked: the project validates; the assembly built from the records is Inventor's own STEP export of that
  state, 523 of 523 solids within 6.2e-11 mm; the mirrored sheet is the designed one (one solid, 58 faces, the
  volume to 4 parts in 10^12). The bowls' floors are 53.02 mm above the screens, and each sheet's middle is
  over its monitor's mounting holes within 0.2 mm. Fit: each sheet touches its four carriers and shares 29 mm3
  with the short rail, whose slot its edge enters; the tank support frame interferes with nothing else and its
  platform touches both monitors; the mounts' keys are in their rail as before.
- The constraints, read in Inventor on the Windows side: 372 in the seven assembly documents (306 before), no
  joint, none suppressed, none unhealthy; each sheet held by three in the tank support frame, with no degree
  of freedom left and not grounded.
- Pictures for the researcher were drawn from this state with Blender and are in the ignored
  `.cache/pictures/2026-12-10-for-the-researcher/`.
