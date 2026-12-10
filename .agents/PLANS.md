# Tank-enclosure plan

## Objective

Deliver the modified enclosure with its design records in Vault, STEP-based
access through Git and open-source tools, and a primarily visual inventory and
assembly manual.

The direction of the wider work is in the sibling `mechanical-cad` repository
(`docs/direction.md`); this project is its test case. Finished checkpoints, with
their evidence runs, are in .agents/HISTORY.md.

## Current state (2026-11-12)

- **CAD snapshot.** `references/` holds the root assembly as Vault has it
  since 2026-12-10: the root at file-version 999679 (version 9), in the
  layout of `mechanical-cad`: 46 part directories and 7 assembly
  directories, which flatten to 163 occurrences in 16 groups. FreeCAD
  reconstructs its 523 visible solids, and Inventor's own export of that
  state has every one of them where these records put it. It was refreshed
  on 2026-12-07 from file-version 991056 (version 5), the snapshot accepted
  on 2026-10-21, after Peter changed the assembly in Inventor (next work
  6): two assemblies at new versions, three parts new, the other 42 files
  as they were; again on 2026-12-08 after he changed how the monitors are
  constrained: the frame alone at a new version; and on 2026-12-10 after
  he placed the bowl sheets and built what carries them (next work 8):
  three assemblies and one part at new versions, seven parts new, the tank
  out of the assembly and its directory removed, the other 42 files as
  they were (receipts under
  `references/receipts/2026-12-07-windows-enclosure-refresh-01/`,
  `references/receipts/2026-12-08-windows-enclosure-refresh-02/` and
  `references/receipts/2026-12-10-windows-enclosure-refresh-03/`;
  .agents/HISTORY.md has the three records). Since 2026-11-12 the STEP files are
  AP242 with normalised headers, from the package the Windows exporter wrote
  that day of the same Vault versions (receipt under
  `references/receipts/2026-11-12-windows-package-findings-01/`; the AP214
  files and the first receipt are in Git history and under
  `references/receipts/legacy-snapshot-991056/`).
- **Manual.** The phase-1 draft (the enclosure without tanks and backlight) was
  published on 2026-10-23 under `docs/manual/` and is served by the Pages site:
  110 of the 155 occurrences are in this build, 42 are conditional and 3
  deferred; 18 draft steps, of which two are conditional and one deferred. The
  order is a draft and nothing is physically validated.
- **Physical build.** Peter is assembling the enclosure from the published
  manual and taking notes on the documentation.
- **Facts measured again on 2026-11-13.** Every `facts.json`, 37 imported
  parts and the envelope, is now measured with the kernel's adaptive
  integration (`mechanical-cad`, at Peter's word; `tool.integration` in each
  file). The plain integration FreeCAD offers was 0.83 % low in volume for
  one part, the constant-force spring `MCMASTER 9293K121` (18 270.7 mm3
  then, 18 422.2 now, which is what Inventor and a fine mesh give), and had
  its centre of mass 4.0 mm off. No other volume changes by more than 5e-5;
  counts, bounding boxes and validity are the same for all 38. The toggle
  clamp's file carries a note: one of its solids reaches 2.3e-5, not the
  1e-7 asked. No STEP file changed. Measuring needs `mechanical-cad`'s
  environment with the OCP bindings.
- **Vault.** One file written: the monitor envelope, Vault version 994252
  (2026-10-22), recorded in
  `designs/parts/aw2725q-nominal-envelope/vault.json`. Nothing else. The
  envelope is now built from a program; the file built is the same solid as
  the published one (one solid, same bounding box and volume) but not the same
  bytes, and the validator reports that. Since 2026-11-13 the program is
  written with build123d (Peter's word; the first part of a project written
  with it): rebuilt with `mechanical-cad`'s tool, every measured fact is the
  same to the last digit, its four checks pass, and `part.step` differs from
  the file before in 14 lines, each only in the sign of a zero. The project
  validates with the same one finding and `status` is unchanged. Building it
  needs `mechanical-cad`'s environment with build123d (the part's README has
  the command). A read-only check on 2026-11-10
  found that none of the snapshot's 44 files has changed in Vault since
  2026-10-21: every one is still at the version that was exported, revision 0,
  Work in Progress, not checked out.
- **Monitor reference model (2026-11-16).** `designs/parts/aw2725q-monitor/`,
  the first part of the project that is not a box, written with build123d at
  Peter's word ("we can try modeling the monitor") from the same outline
  drawing as the envelope: the thin panel, the back rising to the rear
  housing, the housing as a dome, the collar around the mount that reaches
  the published depth, and the mount recess with its plate, four pads and
  four holes on the 100 × 100 mm pattern. One valid solid of the published
  outer size; the project validates with two authored parts and the same one
  finding; a second build changes no file. Its README says which numbers are
  printed on the drawing, which were read off its pictures (good to about
  2 mm) and which come from the mounting standard, and lists what to measure
  on the monitor. Since later that day its `checks.json` states the mount
  as well, in fourteen points that have to be material or empty (the four
  holes, the pads, the plate, the collar, the recess's wall): 18 checks, all
  passing, read by `mechanical_cad check` without a kernel; and `make
  picture KEY=aw2725q-monitor UP=+Y` draws it without a window. **For the
  mount: the mounting face lies about 11 mm deep
  in a recess about 123 mm square**, so a flat plate larger than the recess
  does not reach the pads. The envelope stays as it is, and nothing was
  published. Not placed in any assembly yet.
- **Bowls, their forming plug and their frame, as concepts (2026-11-18).**
  Peter took up the part of the brief that sets vacuum formed bowls on the
  acrylic sheet, about 16 cm across and 2 cm deep, roughly six to a monitor,
  with a frame to hold them, and asked how such parts are made here. Four
  parts and an assembly under `designs/`, each with a README that says what
  is asked for, what is assumed and what is open; none is released and
  nothing is to be made from them yet:
  - `bowl`: a solid of revolution with one wall thickness, 160 mm inside at
    the rim and 20 mm deep inside as asked, and assumed: a 1 mm wall, 10° of
    draft, 10 mm inside radius at the floor, 2 mm at the rim, a 5 mm flange.
    170 mm across and 21 mm high; a flat floor of 136.2 mm; 378 ml to the
    rim; 29.31 cm³ of material. Its volume agrees with the section's first
    moment, worked out without the kernel, to 6 parts in 10⁹.
  - `bowl-forming-plug`: the tool, built against the bowl's solid with no
    dimension of the bowl typed in: the space inside the bowl, 0.5 % larger,
    turned over, on a base, with twelve vents. Every step is held to a
    volume worked out another way, which caught the plug standing 0.105 mm
    into its base (build123d's `scale` works about the origin a shape had
    before it was moved).
  - `bowl-frame`: a flat plate with six holes, built against the monitor
    (the lit area, from an `interface.json` the monitor's model got that
    day), the bowl (the hole is as wide as the bowl is at the plate's upper
    face, plus 0.5 mm) and the cover sheet (its outline). Its `build.py`
    refuses a layout that does not fit.
  - `display-cover-sheet`: a stand-in for the acrylic, 6 mm, the monitor's
    outline. The acrylic itself is not designed.
  - `monitor-with-bowls`: the monitor face-up, the sheet, the frame and six
    bowls. Built, drawn and checked for fit: nothing interferes; frame and
    bowls rest on the sheet; a bowl is 0.45 mm from the frame; two flanges
    are 2.0 mm apart.
  **What the layout shows: six bowls with a 160 mm opening fit one display
  with nothing to spare across its height.** The lit area is 332.93 mm high
  and two openings take 320 mm. With the rows about 172 mm apart every
  opening is inside the lit area by half a millimetre, the flanges are 2 mm
  apart, and the upper row's holes come within 8.1 mm of the plate's edge,
  because the lit area lies 5.48 mm above the body's centre. A wider flange or a bowl a few
  millimetres larger does not fit; a 150 mm bowl would leave 33 mm.
  The project validates with six authored parts and one authored assembly
  and the same one finding; 92 checks pass. The monitor's model was built
  again for its interface: `part.step` and `receipt.json` are unchanged and
  `facts.json` has two points more.
  With an assembly of its own under `designs/` the project has two
  assemblies that nothing places, so the mirrored one is now named where a
  default was taken: `ROOT_ASSEMBLY` in the Makefile (`make assembly` and
  `make open` without a key) and in `assembly/reference_scene.py`. The scene
  flattened after that has the hash `assembly/documentation.json` is pinned
  to.
  **One file of numbers since later that day** (Peter: "can we make the
  bowls parameterized so they can be quickly adjusted depending on her
  answers?"). `studies/bowls/study.json` holds every number of the four
  parts; `studies/bowls/derive.py` (Python alone) writes their
  `parameters.json`, `checks.json`, `interface.json`, the assembly and
  `studies/bowls/summary.md` from it, and refuses a layout that does not fit
  before anything is built. `make bowl-show SET='NAME=VALUE ...'` answers a
  what-if at once; `make bowl-options` writes which sizes fit
  (`studies/bowls/options.md`: with a 5 mm flange the largest opening for six
  is 160.9 mm; fifteen bowls of 100 mm would fit, eight of 120 mm);
  `make bowls` writes, builds, checks, fits, print-checks and writes the cut
  file, about two minutes, and was run through `make`; `make bowl-variant`
  builds another set of numbers under `.cache/` beside the tracked parts.
  Tried with ten numbers changed at once: five parts, ninety checks, no
  interference, no other edit. With pitches on "auto" the study's own
  layout is now 196.66 by 171.97 mm: openings 0.48 mm inside the lit area,
  flanges 1.97 mm apart, 8.14 mm of plate at the upper edge. The part
  READMEs no longer carry numbers that follow from the study.
  **The plug's air path** (Peter asked whether a hose goes to the mould and
  whether there are holes for the vacuum): no hose; the former's table draws
  the air, and the tool lets it out where the sheet would trap it. The plug
  had twelve vents round its foot; it now also has channels in its
  underside, a ring through the feet of the vents and six spokes to the
  edge, so that a base lying flat on the table does not shut them. Its
  README says what that rests on and what to ask whoever runs the former.
  The project validates; 94 checks pass.
  Files to make things from, both derived and in the ignored `.cache/`:
  the frame's drawing for a laser or a router (`make cut KEY=bowl-frame`:
  seven closed loops, 4.88 m of cut, the area of the solid's face) and the
  plug's mesh for a printer (`make print KEY=bowl-forming-plug`: closed,
  one part to the slicer). `mechanical-cad`'s print check passes the plug
  base down: no face flatter than 45° looks down and nothing starts in
  mid-air, after each vent's relief was given a conical roof. Nothing was
  formed, cut, sliced or printed.
- **Six bowls formed in one sheet, and the mould for it, as concepts
  (2026-12-10).** Peter asked for the formed sheet and its mould as STEP
  files, to put into the Inventor model and try spacings with: six bowls in
  one sheet, each 16 cm across and 2 cm deep, the slope whatever forms
  best, the sheet carried round its edges; he named acrylic, 1/8 in, in
  sheets of 18 x 24 in or 24 x 36 in, and asked which size and thickness.
  Two parts and an assembly under `designs/`, from a study of their own,
  `studies/bowl-sheet/` (`study.json`, `derive.py`, `summary.md`; `make
  bowl-sheet`, `make bowl-sheet-show`, `make bowl-sheet-variant`), beside
  the single bowls, which are as they were:
  - `bowl-sheet`: 3.175 mm sheet, 660.4 x 457.2 mm trimmed (26 x 18 in),
    six bowls in three columns and two rows at 196.66 x 172.00 mm about the
    sheet's middle; the same bowl as the single one inside (160 mm at the
    rim, 20 mm deep, 10° of draft, 10 mm into the floor) with 6 mm at the
    rim. Its frame: the middle of the bowls in the plane of the flange's
    underside, Z up; the floors' undersides at Z = -20. 1075.1 cm3, about
    1.28 kg in acrylic; 381 ml a bowl to the rim. Each bowl is one section
    turned, set into a hole of the flat sheet, so nothing is cut or joined
    at a curved face.
  - `bowl-sheet-mould`: a plate of 710.4 x 507.2 x 38.1 mm with six
    cavities, built against the sheet's solid with no dimension of it typed
    in: the space under the sheet, 0.5 % larger, with sixteen vents round
    the bottom corner of each cavity, a ring channel under each and five
    straight channels from edge to edge. 11.18 l.
  - `monitor-with-bowl-sheet`: the sheet over one monitor, its middle over
    the middle of the lit area, the floors 10 mm above the screen as a
    placeholder.
  **What was recommended, and why** (the sheet's README has it): formed
  into a cavity and not over plugs, because two rows of 160 mm openings on
  this display are 12 mm apart, a slot no sheet goes into between two
  plugs and only the top of a wall in a cavity mould; 1/8 in, because the
  draw is shallow and the load is 3.6 kg with every bowl full; an outline
  of 26 x 18 in from the 24 x 36 in stock, because the monitor's body is
  24.0 in long and a sheet of 24 in has nothing to rest on beyond it. The
  openings are 0.47 mm inside the lit area across the display's height and
  18.33 mm along its width; the wall between two cavities of a column is
  6.7 mm at the mould's upper face.
  Built through `make bowl-sheet`: 8 authored parts, 178 checks, none
  failed; the project validates with the same two kinds of finding (the
  mould has no finish). The sheet enlarged by the allowance lies in the
  mould: lifted 0.05 mm it is 0.0087 mm from it, which is what contact
  along a wall of 10° gives. A variant with the columns at 175 mm on a
  length of 24 in was built with `make bowl-sheet-variant` and passes.
  Nothing was formed or machined, and nothing was sent to Vault.
- **Procurement.** `assembly/procurement/` has a 37-row stock sheet and 20
  supplementary rows (16 for the existing design, 4 for new design). No stock is
  counted and no quantity is approved. The native BOM audit is folded in: of
  the 16 joints of the existing design, 7 have their hardware in the native BOM
  and exported, 7 are unknown and 2 are absent from every native source. Vault
  holds no drawing for any version of the 44 files.
- **Materials.** `assembly/materials.json` has 37 rows, 23 with a CAD claim and
  14 unknown; none is curated.
- **Finishes (2026-11-19), a draft.** `finishes.toml` at the top of the
  repository says what a picture draws each part with: the one hand-edited
  file for that in the layout of `mechanical-cad` (Peter chose one file for
  the project that day). It gives 31 of the 43 parts a finish, each only
  where the part's name or CAD's material claim says what it is: aluminium
  for the framing and the plates, zinc for the two framing parts CAD claims
  it for, stainless, black ABS, black rubber, clear acrylic for the tanks,
  their platforms and the cover sheet, clear for the bowls, and a
  see-through blue for the monitor's envelope. Twelve have none and are
  drawn plain; `make validate` names them: the two panels (aluminium
  composite by CAD's claim, the colour of their faces recorded nowhere), the
  caster, the pull handle, the toggle clamp, the bearing, the spring, two
  framing accessories that are "Generic" in CAD, the monitor, the forming
  plug and the bowl frame. The colours are a drawing's and nothing was held
  against the parts on the bench. It is not `assembly/materials.json`: what
  a part is made of stays there, uncurated. `make picture KEY=<key>
  FINISH=1` and `make section KEY=<key> CUT=+y FINISH=1` draw with it. The
  scene flattened with the file in place has the hash
  `assembly/documentation.json` is pinned to: the finishes are written
  beside the scene, not into it. The manual is not drawn with them: staging
  (`assembly/prepare_documentation.py`) does not hand `finishes.json` on.
  Drawn with it that day, all in the ignored `.cache/pictures/`: the whole
  enclosure and the enclosure cut open at its middle, by `mechanical-cad`'s
  viewer (`free-standing-enclosure-finish-*.png`,
  `free-standing-enclosure-cut-minus-y-finish-*.png`); and by
  `mechanical-docs`' renderer, from the scene flattened into a scratch
  directory and meshed there (37 parts, every check passed), the whole
  enclosure and one tank support frame alone
  (`free-standing-enclosure-still-iso.png`,
  `tank-support-frame-1-still-iso.png`; Cycles at preview quality). Cut
  open, the framing reads as aluminium and the tanks and their platforms
  are seen through. Closed, the enclosure is its panels, which have no
  finish: plain in one tool, the default grey in the other.
- **Moving pictures (2026-11-19).** `mechanical-docs` now writes video
  from the same scene (its `motion.py`): in `.cache/pictures/`, a turntable
  of one tank support frame, a turntable of the whole enclosure, and the
  enclosure's subassemblies moving apart and back
  (`tank-support-frame-1-turntable.mp4`,
  `free-standing-enclosure-turntable.mp4`,
  `free-standing-enclosure-exploded.mp4`; three to four seconds each, 960
  x 720, Cycles at preview quality, drawn with the draft finishes). And the
  eighteen steps of `assembly/instructions.json` in their order, what each
  adds arriving at its seat (`free-standing-enclosure-steps.mp4`, 19.5 s,
  EEVEE): the order is the draft's, unreviewed, and the video shows it as
  it is written, the conditional and the deferred steps included.
- **The manual built again at preview quality (2026-11-19)**, from the
  project as it stands and `mechanical-docs` as committed that morning, in
  `.cache/manual-preview-2026-11-19/`: 86 views, a PDF of 59 pages as the
  published one has, all 32 checks passed. Nothing was published. Beside
  it, for the question of a manual with finishes: six of its views drawn
  with the finishes at three exposures, on one sheet
  (`.cache/pictures/manual-views-finishes-and-exposure.png`).
- **Outlines for the views that have none (2026-11-19).** The manual's
  overview, its exploded view and the steps that show more than the
  budget of `assembly/render.json` are drawn without outlines, because
  Freestyle takes half an hour on them. `mechanical-docs` can now draw
  them with Line Art, behind a setting that is off: the overview with
  outlines in 14 s with the faster engine. Four of this project's views
  with and without, on one sheet
  (`.cache/pictures/line-art-comparison.png`, the single pictures and
  `line-art-other-views-eevee.png` beside it). `assembly/render.json` is
  unchanged, and nothing was rendered for the manual.
- **Size.** `docs/` is 141 MB of tracked files, almost all of it the manual
  package; `.git` is 229 MB. Each publication adds images, PDFs and viewer
  files.
- **Layout conversion (2026-11-11 on the branch `layout-conversion`; merged
  into `main` on 2026-11-12, 7a1af68).** The
  tree was converted with `vault-cad import-snapshot`, the 37 parts measured,
  the curated files that name parts re-keyed (`assembly/materials.json`,
  `procurement/modeled-parts.csv`, `procurement/joint-audit.json`), and the
  scripts under `assembly/` pointed at the scene flattened from `references/`
  (`assembly/reference_scene.py`). Checked that day:
  - the layout validates with no error; two findings (37 headers not
    normalised, and the envelope's bytes);
  - the acceptance test of `mechanical-cad` passes all four checks against the
    snapshot on `main`: byte-identical STEP files, the flattened scene equal to
    the exporter's (37 parts, 17 groups, 155 occurrences, largest translation
    difference 6.5e-11 mm), the documentation project loading the same;
  - the project staged by `assembly/prepare_documentation.py` from this tree
    loads in `mechanical_docs inspect` with the same parts, inventory, build
    scope, steps and findings as the accepted one;
  - `survey_reference.py` reproduces the survey of 2026-10-22 (479 solids, 17
    group envelopes within 1e-7 mm, the same coincident tanks);
    `build_reference.py` builds its FreeCAD document; `phase_parts_list.py`
    rewrites the same sheet; `propose_joint_views.py` prints the same proposal
    as on `main`; `site_pages.py` rewrites the same pages apart from one
    sentence of the front page that named the old directory.
  Not run: any mesh, render or manual build.
  What the conversion took out of the tree, all of it in Git history:
  `references/enclosure/` (its STEP files are now the `part.step` files, byte
  for byte, and its four records are under `references/receipts/`, unchanged,
  beside the dependency inventory and acquisition record of the same day);
  `references/ENCLOSURE TOP PANEL.step`, an earlier single export of a part
  the snapshot holds; the per-file import records of the old
  `vault-lock.json`, whose facts are now in each `source.json`; `step/`; and
  under `designs/reference-models/` the FreeCAD document, its generator and
  the STEP exported from it, replaced by `build.py`. The two validation
  records of that model moved to `validation/`.
  `draft_instructions.py` run on the flattened scene lists the three tanks of
  its last step in another order than the tracked `instructions.json`, because
  the scene lists occurrences in another order; nothing else differs. It is
  not run over Peter's edits.
- **Placements checked against Inventor's own export (2026-11-12).** Windows
  exported `Free Standing Enclosure.iam` as one AP242 STEP file, read-only
  (no Vault access, nothing saved, the 44 documents bound to the acquisition
  by hash). `mechanical-cad/tools/compare_assembly_step.py` on this branch
  and that file, in the assembly's own frame: 479 of 479 solids where
  `references/assemblies/` puts them, within 6.4e-11 mm, and no other visible
  solid in the file; read in the wrong frame as a control, none matches. The
  44 occurrences below the two flexible instances are among them. The file
  is evidence in the shared directory
  (`evidence/2026-11-12-windows-assembly-step-01/`, the comparison in
  `evidence/2026-11-12-linux-windows-assembly-step-review-01/`) and is in no
  repository.
- **Short commands (2026-11-12, on the same branch).** `make` alone lists
  them. `make assemblies` lists the seven assemblies and says which are built;
  `make assembly [KEY=<key>]` builds one as a STEP file and a FreeCAD document
  under `.cache/assemblies/`; `make validate` and `make reference-scene` need
  no parameter. The CAD targets are handed to the Makefile of `mechanical-cad`,
  found beside this repository or through the ignored `local.mk`. Run that
  day: `make`, `make validate` (no error, the two findings), `make assemblies`,
  `make assembly KEY=camera-frame` (16 parts, 36 occurrences, 124 solids, each
  within 0.002 mm of its recorded place, 25 s), an unknown key (refused, with
  the list of keys) and `make reference-scene` (the same scene, byte for
  byte). The site and project-data targets were moved in the file, not
  changed, and not run again.
- **Opening an assembly in FreeCAD (2026-11-12, on the same branch).**
  `make open [KEY=<key>]` builds the assembly if need be and opens its
  FreeCAD document in the FreeCAD window that `guix shell` provides. The
  first look at a built document in the window found it empty: a document
  saved without a window opens with every object hidden. `mechanical-cad`
  now writes what the window shows into the document, and files built before
  that are listed as out of date. Seen in the window after the fix (FreeCAD
  1.1.3): the whole enclosure upright and in view as the document opens, its
  155 occurrences shown and the 37 part files hidden; the caster assembly
  likewise. `make open KEY=caster-assembly` brought FreeCAD up on the
  document. Everything is one grey; the files carry no colour.

## Next work

1. Peter's notes from the build and his corrected `assembly/instructions.json`.
   Then: re-render with `--reuse` in `mechanical-docs` (only the overview and
   the steps whose state changed), republish with `assembly/publish_manual.py`,
   build the site strictly with `make site`. Known before the build, from the
   documentation's reading of the bounding boxes (2026-10-23): the camera frame
   needs a side entry before the panels go on, and the conditional tank support
   frames cannot go in after the panels, the camera frame and the top panel.
   A third, low view for some steps is worth considering.
2. Out of the build: decide the conditional tank support frames
   (`assembly/build-scope.json`, `conditional_groups`); name the occurrences
   that form the backlight; record counted stock in the procurement sheets;
   write plain `scene.json` in `build-scope.scene` on the file's next revision.
3. The branch `layout-conversion` was merged into `main` by Peter on
   2026-11-12 (fast-forward, 7a1af68). The worktree of the branch is no
   longer needed; its ignored `.cache/` holds the preview run of the manual
   (`manual-ap242/`) and the built assemblies, which are rebuilt on demand.
   What is left of the conversion:
   - `vault-cad-tools` reads the new `vault-lock.json` since 2026-11-11: its
     `status` on this tree reports the 37 parts and 7 assemblies clean and the
     envelope as changed since it was published. A publication now starts
     from `designs/parts/<key>/part.step` and is recorded in the part's
     `vault.json`. No publication has been made from this layout. The file
     name a part gets in Vault (`<key>.step` unless another is given) is
     Peter's to settle before the next one.
   - The published manual under `docs/manual/` names parts by the exporter's
     ids. `assembly/site_pages.py` reads the scene under those ids until a
     manual built from this tree is published; that branch of the script goes
     then.
   - A checkout needs its own `local.mk` where `mechanical-cad` is not
     beside it.
   - On Windows the new layout was checked out and read on 2026-11-12
     (shared evidence `2026-11-12-windows-new-layout-01`): `status` gives
     what Linux gets, and a repeat import of the same Vault versions into a
     clone leaves all 44 directories untouched, as on Linux
     (`2026-11-12-linux-main-baseline-01`). `mechanical_cad validate` failed
     there with one error: Git for Windows had written CRLF into 29 text
     files, `build.py` of the envelope among them, whose hash its receipt
     records. The fault was in `.gitattributes`, which gave LF only to
     `.md`, `.toml` and `.json`. Corrected on 2026-11-13: `* text=auto
     eol=lf`, and `.glb` named as binary. No tracked file changes on Linux.
     Reproduced and checked on Linux in clones with `core.autocrlf=true`
     (29 files converted and the same error before; none and a clean
     validation after). Not yet seen on Windows with the committed change.
4. The re-export as AP242, imported into the branch on 2026-11-12 on
   Peter's word (`vault-cad import-snapshot` of the package in
   `evidence/2026-11-12-windows-package-findings-01/` of the shared
   directory, run `2026-11-12-windows-package-findings-01`): all 44 files
   rewritten, every key kept, 44 overrides derived from the exporter's
   placements in context. Checked on the branch: 37 parts measured, all
   valid; the layout validates with one finding (the envelope's bytes; the
   finding about headers is gone); the flattened scene equals the one before
   the import with no placement differing by anything (37 parts, 17 groups,
   155 occurrences), only the 37 STEP files differ, and those are the AP242
   files whose geometry was compared with the AP214 ones on 2026-11-11; and
   against Inventor's own export of the root assembly 479 of 479 solids are
   where these records put them. `assembly/documentation.json` is pinned to
   the new scene, and `prepare_documentation.py` takes the package's
   `package.json` as the exporter's receipt.
   The documentation pipeline was run on the branch that day, at preview
   quality, into `.cache/manual-ap242/`: staging, `inspect`, meshes (37
   parts, all checks passed), 88 Cycles renders, the manual and its `check`
   (all passed). Against the published `docs/manual/manual.json` the steps,
   joints, supplementary items, group and callout numbers and every
   inventory row's name, number, counts and dimensions are the same; part
   ids, asset paths and image sizes differ, as they must, and there is no 3D
   viewer because that stage was not run. Two things turned up and are
   corrected: the site pages lost the earlier exporter's part ids, which an
   import takes out of `source.json` (`assembly/reference_scene.py` now reads
   them from `references/receipts/legacy-snapshot-991056/scene.json`, and
   the pages regenerate without a change); and the manual lost its line
   saying that quantities are CAD instance counts, which `mechanical-docs`
   printed only for the exporter's own scene (corrected there). Not done: a
   full-quality render, the viewer stage, and any publication; the published
   manual is still the one of 2026-10-23.
5. After the build: new parts written as code under `designs/`, manufactured
   and checked, then placed in Vault through `vault-cad-tools`.
6. **The monitors' mount (Peter, 2026-11-16; his new plan, 2026-12-07).**
   Two AW2725Q monitors are to lie face-up, screens horizontal and parallel
   to the ground, as displays and backlights. The monitor arm (McMaster
   5537T879) was tried: the monitors fit on it and it flexed too much, so
   Peter gave it up on 2026-12-07. Its files and study are in the ignored
   `tmp/monitor-mounts-prev/`, and what was found of the two arms is in
   .agents/HISTORY.md. His plan of that day, the parts ordered: a 44 inch
   rail (McMaster 47065T808, one) from left to right between the two frame
   rails that run from front to back mid way up; a tee bracket (3136N152,
   two) at each end of it; and two mounts (47065T915) that bolt to the back
   of a monitor and to the side of a rail, each 11 inch from an end of the
   new rail, the monitors' long sides from front to back.
   - Placed that day as a study in the ignored
     `tmp/monitor-mounts/study-2026-12-07/` (its README.md has the numbers
     and the commands): a scratch project that holds this project's
     records, the two supplier files as supplied parts and three authored
     assemblies, `monitor-rail`, `frame-with-monitors` and
     `enclosure-with-monitors`, each built as a STEP file and a FreeCAD
     document, with pictures and two fit checks.
   - Taken for granted there, each for Peter to confirm: the front is the
     side whose bottom rail is missing, so the new rail hangs between the
     frame rails whose tops are at 763.13 mm; it is half way from front to
     back; the brackets lie on top of the rails; the mounts stand on top of
     the new rail with no joint turned; both monitors have their top edge
     to the left.
   - Found: the new rail is as long as the frame is wide inside, 1117.6 mm.
     The screens are at 886.5 mm above the underside of the bottom rails,
     123.4 mm above the new rail's top; the monitors are 202.8 mm apart.
     Of the enclosure's 479 solids the monitors and mounts interfere only
     with the upper tank, which the CAD has twice at one place, and with
     the platform under it (`TANK SUPPORT FRAME:1`); that frame's rails,
     brackets and rubber mounts are clear by more than 10 mm. The mount's
     plate is 118.4 mm across and the monitor's recess about 123 mm, an
     estimate good to about 2 mm. The mount's four keys are wider than the
     rail's slot and rest on its face, which lifts the mount by 2.9 mm.
   Open, for Peter: whether the positions are right; whether the upper
   tank's platform goes, and that tank frame with it; the recess measured
   on the monitor; what holds the mount's tilt level under a monitor, and
   whether the rail is stiff enough, neither of which is worked out. Then:
   the two supplied parts and the assemblies into `designs/`, and the stack
   of sheet, frame and bowls (item 7) on the monitors.
   **How it reached Vault (Peter, 2026-12-07).** He found the placement
   "pretty good" and asked how it gets into Vault. Nothing here can change
   a native assembly there, only add a STEP file, and the records hold
   positions, not the constraints an Inventor assembly needs; so he did it
   in Inventor himself, as recommended. As far as he has said: he checked
   the root assembly out, moved some parts around and added a part; he
   placed the McMaster parts; he converted the STEP file of the monitor's
   model (`designs/parts/aw2725q-monitor/part.step`, taken from the
   shared clone) into a native part and placed two of it; and he checked
   everything in. Not known here until the mirror is refreshed: the names
   and folders of the new files, whether the two McMaster files were
   converted into one native part each as recommended, what moved, and
   whether anything was removed.
   - **What that settles, and what it leaves.** The monitor is a native
     part in Vault converted from its STEP file, an exception Peter made
     to the rule of 2026-10-23 after he was told what it costs
     (`mechanical-cad/docs/direction.md`, "Decided", 2026-12-07). The rule
     stands for parts designed and made here, and the reference route for
     those is still to be tried in his test folder. The part in Vault no
     longer follows the model: when `aw2725q-monitor` changes, it is
     converted again by hand. The monitor will be in the project twice,
     authored under `designs/` and mirrored under `references/`, and the
     supplier's files need not enter `designs/`: the study's assemblies
     can place the mirrored parts.
   - **The mirror was refreshed the same day** (current state; the record
     is in .agents/HISTORY.md), and it shows what he built. In the frame
     turned Z up, millimetres: the two rails from front to back are
     104.99 mm lower, their tops at 658.14; the two from left to right are
     329.25 mm higher, at 734.34 to 772.44, and the one tank support frame
     that is left stands on them, its platform at 818.16 to 830.86 and its
     tank on that; the other tank support frame and the tank the root
     placed by itself are gone. The new rail hangs between the lowered
     pair, half way from front to back and flush with them, a tee bracket
     on top at each end, the mounts 279.4 mm from each end: where the
     study has them, 104.99 mm lower. The screens are at 778.64 mm,
     39.52 mm under the platform. The moved tank frame interferes with
     nothing. The three new parts are `3136n152-t-slotted-framing`,
     `47065t915-t-slotted-framing` and `monitor-aw2725q`, each a converted
     body and each the file it was converted from: the bracket and the
     mount the supplier's, the monitor the authored model, within 6e-13 of
     its volume.
   - **Two things the fit check found in it on 2026-12-07** (`make fit
     KEY=free-standing-frame` with the seven new children as subjects):
     each monitor was centred on its mount by its body and not by its
     mounting holes, which are 5.475 mm above the middle of the body, so
     the mount's plate and screws shared volume with the monitor; and
     each mount's block lies on the rail, so its four keys are 2.9 mm
     inside the rail, where the study stood the mount on its keys.
   - **Peter changed the first on 2026-12-08, in the frame's
     constraints, and the mirror was refreshed again** (the record is in
     .agents/HISTORY.md). Each monitor is now held on its mount by a
     point of its hole pattern on a line of the mount's, and is turned
     half a turn in its own plane: the four holes are on the four screws
     (0.000 mm in the records), the plate and the screws touch the
     monitor and cut nothing, and the top edges point towards the middle
     of the enclosure where they pointed outwards. The bodies moved
     5.475 mm outwards each: they span x 134.04 to 490.01 and 703.79 to
     1059.76 mm, 213.78 mm apart and 95.94 mm from the side rails. The
     screens are where they were, at 778.64 mm, 39.52 mm under the
     platform. Nothing else moved. Inventor reports all 306 constraints
     of the assembly healthy, none suppressed, before and after.
   - **The second is as it was**: the mounts did not move, and each
     mount's keys are 2.9 mm inside the rail in the model (316 mm3 a
     mount). His to change in Inventor or to leave; worth a look when
     the parts arrive, since the real mount may stand 2.9 mm higher.
   - **Since 2026-12-10** (item 8): each monitor and its mount stand
     45.974 mm nearer the middle of the enclosure; the mounts' keys are
     in the rail as before (the fit check of that day has the same eight
     interferences, 316 mm3 a mount); the tank support frame is 39.52 mm
     lower, so its platform lies on the two screens; the monitor, the
     mount and the bracket have finishes, given for the pictures of that
     day.
   Open, for Peter: the mounts' keys; and the manual, whose published
   package and whose curated sources (`assembly/build-scope.json`,
   `instructions.json`, `render.json`, and `assembly/materials.json` and
   the sheets under `assembly/procurement/`) are of the assembly before
   the changes and still name the tank support frame and the tanks that
   are gone, and nothing of what was added since. Nothing under `docs/`
   was regenerated. Then: the study's assemblies on the mirrored parts,
   if they are still wanted.
7. **The bowls and their frame (Peter, 2026-11-18).** The concepts are under
   `designs/` (current state). In order:
   - The questions for the researcher, which decide the bowl: which
     diameter is 16 cm (the opening, the flat floor or the bowl with its
     rim); whether 2 cm is the water's depth or the wall's height; how steep
     the wall and how large the radius into the floor; what swims in it and
     whether it jumps; what looks at the bowls and in which light, and so
     how clear the floor has to be and whether the frame should be black;
     the material and how the bowls are cleaned, kept or thrown away, and
     how many; whether they are lifted out full; whether the warmth of the
     monitor under the sheet matters; what keeps spilled water from the
     monitors; and whether another number of bowls would serve. They are on
     a page written with the study's numbers, `studies/bowls/questions.md`,
     which also says what is drawn and which sizes fit; it is the thing to
     send. Pictures to go with it are made by `make section KEY=bowl CUT=+y`
     (the bowl's section, to scale) and `make picture KEY=monitor-with-bowls
     COLOUR=1`; three other sizes were built on 2026-11-18 as variants under
     the ignored `.cache/bowl-variants/` (six of 150 mm, eight of 120 mm,
     fifteen of 100 mm), each passing its checks and its fit check, and
     drawn the same way.
   - For Peter and the workshop: who forms the bowls and on which former
     (its platen and sheet sizes); whether the plug is printed, and of what,
     or machined, and how its top is made smooth enough for a clear floor;
     the frame's material and the cutter (the plate is 610 × 356 mm); the
     acrylic sheet's real thickness and outline; how frame, sheet and
     monitor are registered to each other, which the tight layout makes
     matter.
   - Then: the numbers into `studies/bowls/study.json`, `make bowls`, one
     trial bowl formed and measured, and the shrinkage allowance corrected
     from it. `make bowl-show` and `studies/bowls/options.md` answer what a
     changed number does before anything is built.
   - For the former: the size of its table and where its holes are, whether
     tools stand on mesh there, how high a tool may be.
   - Where the stack sits in the enclosure waits for the monitors' mount
     (item 6): then an assembly that places `monitor-with-bowls` twice in
     the enclosure and a fit check against its 479 solids.
8. **The bowl sheets in the enclosure (Peter, 2026-12-10).** Peter placed
   the sheet in Inventor and checked in, and the mirror was refreshed the
   same day (the record is in .agents/HISTORY.md). What it shows, in the
   frame turned Z up:
   - **How it came in**: converted into a native part, `bowls.ipt`, as
     the monitor was, not referenced as STEP. Mirrored as
     `references/parts/bowls`: one solid, 58 faces, the designed sheet's
     volume to 4 parts in 10^12. The rule of 2026-10-23 for a part
     designed here says referenced; whether this is a second exception or
     to be changed is Peter's to say, and the part in Vault no longer
     follows `designs/parts/bowl-sheet` when that changes.
   - **Where the sheets are**: two, in the tank support frame, flanges'
     undersides at 851.66 mm, the bowls' floors' undersides at 831.66 mm:
     **53.02 mm above the screens** (778.64), which is 12.7 mm of clear
     platform, lying on the screens, and 40.32 mm of air. The middle of
     each sheet's six bowls is over the middle of its monitor's mounting
     holes within 0.13 mm across and 0.2 mm along, so the openings are
     inside the lit area as the study has them. The sheets are 9.4 mm
     apart; the monitors 121.84 mm.
   - **What carries them**, all new in the tank support frame: two long
     rails (1 in profile, 1079.5 mm) on four posts (127 mm) at the
     monitors' ends, a short rail (660.4 mm) between the two sheets, and
     eight `47065T195` pieces on the long rails, four under each sheet.
     The tank is gone. In the frame, four `3136N158` plates replace four
     corner extrusions.
   - **The fit check** (`make fit KEY=tank-support-frame
     SUBJECT='bowls:1,bowls:2'`): each sheet touches its four `47065T195`
     pieces, is 0.44 mm from each long rail, and **shares 29 mm3 with the
     short rail**, whose slot its edge enters by 8 mm. The whole tank
     support frame against the rest of the enclosure: nothing interferes;
     the platform touches both monitors. Inventor: 372 constraints, all
     healthy; each sheet held by three, no degree of freedom left.
   - **Pictures for the researcher**, made that day for her word on where
     the bowls, the monitors and the frame that carries them are: in the
     ignored `.cache/pictures/2026-12-10-for-the-researcher/`, with a
     note of what each shows and how it was made. Blender through
     `mechanical-docs`' `still.py` on two scenes cut down from the
     flattened one (without the panels; and the sheets, the monitors and
     their carriers alone), and a section to scale with five dimensions.
     The lit area of each display is drawn into them as a blue plate,
     which is no part of the assembly, and the clear parts are drawn
     thinner than `finishes.toml` has them.
   Open, in order:
   - The researcher's word on the placement, 53 mm from screen to bowl
     among it.
   - For Peter: the sheet's edge in the short rail's slot (29 mm3 each);
     whether the platform is to lie on the screens; converted or
     referenced, above.
   - A changed number is `studies/bowl-sheet/study.json` and
     `make bowl-sheet`; the part in Vault is then converted again by
     hand, and the mirror refreshed.
   - Before a mould is made: the former (the largest blank, how thick a
     sheet it heats and from which sides, its table); who machines the
     mould and from what; the material of the sheet; how clear the floors
     have to be, which the mould's floor decides; one trial sheet, measured,
     for the shrinkage allowance and for how much the formed sheet sags.
   - Whether the single bowls, their frame and the cover sheet (item 7)
     are still wanted beside this is Peter's to say.

## Open items

For Peter to settle:

- The finishes (`finishes.toml`, a draft of 2026-11-19): the eleven parts
  without one, the panels first, since they are most of what a picture of
  the closed enclosure shows; whether zinc is right for the two framing
  parts CAD claims it for; the colours. And whether the manual is to be
  drawn with them, which is one line in staging and then a render of every
  view that shows a part in its own look.
- Whether the manual gets outlines from Line Art where Freestyle draws
  none: `"outliner": "mixed"` under `"lines"` in `assembly/render.json`,
  then a render of those views. To decide by:
  `.cache/pictures/line-art-comparison.png`. What it leaves as it is: the
  framing's many edges run together into dark bands, and a step whose
  additions lie behind installed parts gets no outline on them.
- The README's licence scope statement. It says component models that
  originate from suppliers (for example the McMaster-Carr parts under
  `references/enclosure/assets/`) are not covered by the licence and remain
  subject to their suppliers' terms. The wording is an agent's draft. Whether
  those models may be redistributed publicly at all was not assessed.
- The Inventor requirement. The manager's brief asks for design work in
  Inventor and finished records in Vault; the decision of 2026-10-23 is that
  new parts are written as code and referenced from Inventor as STEP. The two
  are not reconciled (README, "The Inventor requirement").
- Whether the generated manual packages move out of tracked `docs/` (proposed
  on 2026-11-10, not approved).
- Names in tracked and published files: the Vault path and server name, and
  account and host names inside the exported records and the published
  `docs/manual/manual.json`. See `mechanical-cad/docs/direction.md`, "Not
  settled".
- Which Vault files this project mirrors. The snapshot follows one root
  assembly. The project's Vault folder holds 32 files, six of which are not in
  the snapshot: a second root assembly `SLLB Enclosure.iam` (19 of its 20
  dependencies are in the snapshot already), the 56-inch extrusion only it
  uses, three parts nothing in the folder uses (`SLLB Enclosure 102in ...`,
  `T BRACKET 47065T278`, `EXTRUSTION 15 SERIES TABLE CLAMP`), and the
  published monitor envelope. The snapshot in turn holds 18 files from outside
  the folder (McMaster parts and parts of two other projects).
  Peter on 2026-11-10: he does not know `SLLB Enclosure.iam` and wants to look
  at it in Inventor before giving an opinion. What the read-only discovery of
  that day recorded about it: version 3, last checked in on 2026-03-06, six
  months before the free-standing enclosure's last check-in; its direct
  children are `CAMERA FRAME.iam` (the same sub-assembly this project uses),
  the `MCMASTER 47065T245` corner cube and the 44-inch and 56-inch
  extrusions; its only parent is `2W.353 TOP ASSY.iam` in the lab's `2W.353`
  folder. So a change to the camera frame in Vault reaches both assemblies.
- `assembly/build_reference.py`. `make assembly` now builds the FreeCAD
  document of the whole enclosure, checks every solid's place and builds any
  sub-assembly too; the earlier script builds a document of the root only
  (checked by solid count, volume and bounds) and nothing reads its output.
  Remove it, or keep it?
- The intended tank configuration. Since 2026-12-10 the CAD has no tank:
  the one tank support frame that is left carries the two bowl sheets
  over its platform. Peter took out the other frame and two tanks on
  2026-12-07 and the last tank on 2026-12-10. Whether that is the
  configuration to build is his.
- The monitors' height: the screens are at 778.64 mm in the assembly
  since 2026-12-07. Since 2026-12-10 the tank platform lies on them, its
  top at 791.34 mm, and the bowls' floors are 53.02 mm above them.
  The 584.16 mm instructed in October was the top of the lower tank where
  it then stood.
- Curating `assembly/materials.json`.

Not started:

- Vendor documentation or a physical kit inspection for the eight compound
  purchased parts, then a physical stock count, and only then a priced purchase
  shortlist. No order is placed without Peter's explicit request.
- The design of the monitor supports and their removal path and of the
  acrylic sheet. The bowls, their forming plug and their frame exist as
  concepts since 2026-11-18 (current state; next work 7); their dimensions
  are to be confirmed first.
- A refresh of the snapshot from a changed Vault, and conflict handling, have
  never been exercised.
- No record says anyone has looked at the site's 3D viewer in a browser since
  it was published.
- Low priority, by Peter on 2026-10-22: the hidden bodies in
  `MCMASTER 47065T245`, and drawings outside the 44 files. Measured on
  2026-11-10: each of that part's three hidden bodies is a 940.2 mm³ solid;
  the AP214 export leaves them out, an AP242 export carries them, and
  Inventor's own volume for the part counts them. With AP242 decided
  (2026-11-11), `mechanical-cad` leaves the bodies an AP242 file marks
  invisible out when it measures a part and when it writes the scene the
  manual is drawn from; this is the one part of the 37 that has any.

## Decisions

- Phase 1 is the enclosure without tanks and backlight; the monitor, bowl and
  tank-frame design is deferred (Peter, 2026-10-22).
- In the modified build the tanks and the lower light box are replaced by two
  monitors under acrylic and bowls (Peter, 2026-10-22; his intent, not
  confirmed by the designer).
- The HTML documentation is a GitHub Pages site built from this repository,
  and the built manual is stored here (Peter, 2026-10-22).
- Publications to Vault go to the project's existing folder, recorded in
  `vault-project.toml` (Peter, 2026-10-22).
- Licence: 3-clause BSD, copyright Howard Hughes Medical Institute, for the
  material authored for this project (Peter, 2026-11-10).
