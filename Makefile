# Short forms of this project's commands. `make` alone lists them.

# The mechanical-cad checkout, whose commands the CAD targets run. It is looked for beside this
# repository. When it is somewhere else, say so once: in local.mk here, which Git ignores, with the line
#     MECHANICAL_CAD = /path/to/mechanical-cad
# or in the environment.
-include local.mk
MECHANICAL_CAD ?= ../mechanical-cad
MECHANICAL_CAD_MAKE = $(MAKE) --no-print-directory -C "$(MECHANICAL_CAD)" PROJECT="$(CURDIR)"
# The assembly mirrored from Vault: what `make assembly` and `make open` build when no KEY is given. It is named
# because designs/assemblies/ holds assemblies of its own that nothing places.
ROOT_ASSEMBLY = free-standing-enclosure

# Documentation site (GitHub Pages). The manual itself is produced by the mechanical-docs
# recipe in assembly/documentation-workflow.md and committed under docs/manual/.
GUIX_SHELL_SITE = guix shell --pure -m .guix/manifest-site.scm
SITE_DIR = site

.DEFAULT_GOAL := help
.PHONY: help mechanical-cad validate check part fit cut print print-check section bowls bowl-pictures bowl-show bowl-options bowl-variant bowl-sheet bowl-sheet-show bowl-sheet-pictures bowl-sheet-variant assemblies assembly open picture reference-scene site site-serve site-pages \
        phase-parts-list draft-instructions materials-manifest

help:
	@echo "CAD, run by mechanical-cad ($(MECHANICAL_CAD)):"
	@echo "  make validate            check references/ and designs/ against the layout"
	@echo "  make part KEY=K          build the authored part K from its program or its FreeCAD document"
	@echo "  make check               evaluate the checks of every authored part"
	@echo "  make fit KEY=K SUBJECT='NAME[,NAME]'   do those children of the assembly K fit among the rest"
	@echo "  make assemblies          list the assemblies, and which are built"
	@echo "  make assembly            build the whole enclosure as one STEP file and one FreeCAD document"
	@echo "  make assembly KEY=K      build the assembly K of that list"
	@echo "  make open                build the whole enclosure if need be, then open it in the FreeCAD window"
	@echo "  make open KEY=K          the same for the assembly K"
	@echo "  make picture KEY=K       pictures of a part, or of a built assembly, into .cache/pictures/"
	@echo "                           [VIEWS=iso,below,+x] [UP=+Y]: where the camera stands, which axis is up"
	@echo "                           [CUT=+y] [CUT=-x=12.5] [COLOUR=1]: cut open; every part in a colour of its own"
	@echo "                           [FINISH=1]: every part as finishes.toml says, in place of COLOUR"
	@echo "  make section KEY=K CUT=+y   what a plane cuts, as a drawing to scale with every part in its colour (SVG)"
	@echo "                           [FINISH=1]: every part in the colour of its finish"
	@echo "  make cut KEY=K           the drawing to cut a plate from sheet, into .cache/cut/, checked against the solid"
	@echo "  make print KEY=K         the mesh to print a part from, into .cache/print/, checked and shown to a slicer"
	@echo "  make print-check KEY=K   will the part print as it lies: the plate, overhangs, material that starts in mid-air"
	@echo "  make reference-scene     flatten the scene the manual and the scripts under assembly/ read"
	@echo "The bowls over a monitor, from one file of numbers (studies/bowls/study.json; studies/bowls/README.md):"
	@echo "  make bowls               write what follows from the study, build the parts, check them and their fit"
	@echo "  make bowl-pictures       the bowl's section to scale, the bowls on a monitor in colour, the stack cut through a row"
	@echo "  make bowl-show SET='opening_diameter=150 flange_width=8'   what would follow from other numbers; nothing is written"
	@echo "  make bowl-options        which bowl sizes fit a monitor (studies/bowls/options.md)"
	@echo "  make bowl-variant NAME=N SET='...'   the same parts with other numbers, built in .cache/bowl-variants/N"
	@echo "Six bowls formed in one sheet, and the mould (studies/bowl-sheet/study.json; studies/bowl-sheet/README.md):"
	@echo "  make bowl-sheet          write what follows from the study, build the sheet and its mould, check them"
	@echo "  make bowl-sheet-show SET='pitch_x=180 sheet.length=609.6'   what would follow from other numbers; nothing is written"
	@echo "  make bowl-sheet-pictures the sheet and the mould as pictures, and the sheet over a monitor cut through a row"
	@echo "  make bowl-sheet-variant NAME=N SET='...'   the same parts with other numbers, built in .cache/bowl-sheet-variants/N"
	@echo "Documentation site:"
	@echo "  make site                build it into $(SITE_DIR)/"
	@echo "  make site-serve          serve it locally"
	@echo "  make site-pages          regenerate its pages from the published manual package"
	@echo "Project data, from the CAD snapshot:"
	@echo "  make phase-parts-list    make draft-instructions    make materials-manifest"
	@echo "Built assemblies and the scene are under .cache/, which Git ignores."

# The CAD targets need the mechanical-cad checkout.
mechanical-cad:
	@test -f "$(MECHANICAL_CAD)/Makefile" || { \
	  echo "There is no mechanical-cad checkout with a Makefile at $(MECHANICAL_CAD)."; \
	  echo "Say where it is: put the line  MECHANICAL_CAD = /path/to/mechanical-cad  in local.mk here (Git ignores it)."; \
	  exit 2; }

validate: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) validate

# An authored part under designs/parts/, from its program or its FreeCAD document; then its checks.
# mechanical-cad's docs/adding-a-part.md walks through adding one.
part: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) part KEY="$(KEY)"

check: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) check

fit: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) fit KEY="$(KEY)" SUBJECT="$(SUBJECT)" CLEARANCE="$(CLEARANCE)"

# Files to make an authored part from, derived and ignored: a drawing for a plate cut from sheet, a mesh for a
# printed part. Each is checked against the part's solid.
cut: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) cut KEY="$(KEY)"

print: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) print KEY="$(KEY)" DEFLECTION="$(DEFLECTION)"

print-check: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) print-check KEY="$(KEY)" UP="$(UP)" ANGLE="$(ANGLE)" STEP="$(STEP)"

# The bowls, their forming plug and their frame follow from one file of numbers, studies/bowls/study.json.
# studies/bowls/derive.py writes each part's parameters, checks and interface and the assembly from it; the parts
# are then built in the order of what each is built against, checked, and the stack checked for fit.
BOWLS_DERIVE = guix shell --pure -m manifest.scm -- python3 -B studies/bowls/derive.py
BOWL_VARIANTS = .cache/bowl-variants
BOWL_VARIANT_MAKE = $(MAKE) --no-print-directory -C "$(MECHANICAL_CAD)" PROJECT="$(CURDIR)/$(BOWL_VARIANTS)/$(NAME)"

bowls: mechanical-cad
	$(BOWLS_DERIVE)
	@$(MECHANICAL_CAD_MAKE) parts KEY="bowl-forming-plug bowl-frame"
	@$(MECHANICAL_CAD_MAKE) check
	@$(MECHANICAL_CAD_MAKE) assembly KEY=monitor-with-bowls
	@$(MECHANICAL_CAD_MAKE) fit KEY=monitor-with-bowls SUBJECT="$$($(BOWLS_DERIVE) --subjects)" CLEARANCE=3
	@$(MECHANICAL_CAD_MAKE) print-check KEY=bowl-forming-plug
	@$(MECHANICAL_CAD_MAKE) cut KEY=bowl-frame

# Pictures to go with the questions for the researcher, into .cache/pictures/: the bowl's section as a drawing to
# scale, the bowls on a monitor from above and at an angle with every part in a colour of its own, and the stack
# cut through the first row of bowls, as a drawing and as a picture.
bowl-pictures: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) section KEY=bowl CUT=+y
	@$(MECHANICAL_CAD_MAKE) picture KEY=monitor-with-bowls COLOUR=1 VIEWS=+z,iso
	@$(MECHANICAL_CAD_MAKE) section KEY=monitor-with-bowls CUT="$$($(BOWLS_DERIVE) --row)"
	@$(MECHANICAL_CAD_MAKE) picture KEY=monitor-with-bowls COLOUR=1 CUT="$$($(BOWLS_DERIVE) --row)" VIEWS=-y,iso

# What would follow from other numbers, at once and without writing anything: make bowl-show SET='depth=25'
bowl-show:
	@$(BOWLS_DERIVE) --show $(SET)

bowl-options:
	@$(BOWLS_DERIVE) --options

# The same parts with other numbers, as a project of their own under the ignored .cache/, built and checked:
# something to look at beside the tracked parts without changing them.
bowl-variant: mechanical-cad
	@test -n "$(NAME)" || { echo "name the variant: make bowl-variant NAME=150mm SET='opening_diameter=150 flange_width=8'"; exit 2; }
	$(BOWLS_DERIVE) --out "$(CURDIR)/$(BOWL_VARIANTS)/$(NAME)" $(SET)
	@$(BOWL_VARIANT_MAKE) parts KEY="bowl-forming-plug bowl-frame"
	@$(BOWL_VARIANT_MAKE) check
	@$(BOWL_VARIANT_MAKE) assembly KEY=monitor-with-bowls
	@$(BOWL_VARIANT_MAKE) fit KEY=monitor-with-bowls SUBJECT="$$($(BOWLS_DERIVE) --subjects "$(CURDIR)/$(BOWL_VARIANTS)/$(NAME)/studies/bowls/study.json")" CLEARANCE=3
	@$(BOWL_VARIANT_MAKE) print-check KEY=bowl-forming-plug
	@echo "The variant is in $(BOWL_VARIANTS)/$(NAME); open it with: make -C $(MECHANICAL_CAD) open PROJECT=$(CURDIR)/$(BOWL_VARIANTS)/$(NAME) KEY=monitor-with-bowls"

# Six bowls formed in one sheet and the mould the sheet is formed into follow from studies/bowl-sheet/study.json.
# studies/bowl-sheet/derive.py writes each part's parameters, checks and interface and the assembly from it; the
# mould is built against the sheet's solid, so the sheet is built first.
BOWL_SHEET_DERIVE = guix shell --pure -m manifest.scm -- python3 -B studies/bowl-sheet/derive.py
BOWL_SHEET_VARIANTS = .cache/bowl-sheet-variants
BOWL_SHEET_VARIANT_MAKE = $(MAKE) --no-print-directory -C "$(MECHANICAL_CAD)" PROJECT="$(CURDIR)/$(BOWL_SHEET_VARIANTS)/$(NAME)"

bowl-sheet: mechanical-cad
	$(BOWL_SHEET_DERIVE)
	@$(MECHANICAL_CAD_MAKE) parts KEY="bowl-sheet-mould"
	@$(MECHANICAL_CAD_MAKE) check
	@$(MECHANICAL_CAD_MAKE) assembly KEY=monitor-with-bowl-sheet
	@$(MECHANICAL_CAD_MAKE) fit KEY=monitor-with-bowl-sheet SUBJECT="BOWL SHEET:1" CLEARANCE=5

bowl-sheet-show:
	@$(BOWL_SHEET_DERIVE) --show $(SET)

# Pictures into .cache/pictures/: the sheet and the mould from above and below, the sheet over a monitor in
# colour, and that stack cut through the middle of the first row of bowls as a drawing to scale.
bowl-sheet-pictures: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) picture KEY=bowl-sheet VIEWS=iso,below UP=+Z
	@$(MECHANICAL_CAD_MAKE) picture KEY=bowl-sheet-mould VIEWS=iso,below UP=+Z
	@$(MECHANICAL_CAD_MAKE) picture KEY=monitor-with-bowl-sheet COLOUR=1 VIEWS=+z,iso
	@$(MECHANICAL_CAD_MAKE) section KEY=monitor-with-bowl-sheet CUT="$$($(BOWL_SHEET_DERIVE) --row)"

bowl-sheet-variant: mechanical-cad
	@test -n "$(NAME)" || { echo "name the variant: make bowl-sheet-variant NAME=tight SET='pitch_x=175'"; exit 2; }
	$(BOWL_SHEET_DERIVE) --out "$(CURDIR)/$(BOWL_SHEET_VARIANTS)/$(NAME)" $(SET)
	@$(BOWL_SHEET_VARIANT_MAKE) parts KEY="bowl-sheet-mould"
	@$(BOWL_SHEET_VARIANT_MAKE) check
	@$(BOWL_SHEET_VARIANT_MAKE) assembly KEY=monitor-with-bowl-sheet
	@$(BOWL_SHEET_VARIANT_MAKE) fit KEY=monitor-with-bowl-sheet SUBJECT="BOWL SHEET:1" CLEARANCE=5
	@echo "The variant is in $(BOWL_SHEET_VARIANTS)/$(NAME); its STEP files are designs/parts/bowl-sheet/part.step and designs/parts/bowl-sheet-mould/part.step there"

# What can be built: every assembly under references/assemblies/ and designs/assemblies/.
assemblies: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) assemblies
	@echo "Build one: make assembly KEY=<key>   (make assembly alone builds the top-level one)"

# One STEP file and one FreeCAD document of an assembly, in the ignored .cache/assemblies/.
# They are for looking at; the part files and the manifests under references/ stay the source.
assembly: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) assembly KEY="$(or $(KEY),$(ROOT_ASSEMBLY))"

# The same, then the FreeCAD document opened in the FreeCAD window, which guix shell provides.
# The command returns when the window is closed.
open: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) open KEY="$(or $(KEY),$(ROOT_ASSEMBLY))"

# Pictures without a window, for a person or an agent to look at: of a part from its part.step, of an
# assembly from the file `make assembly` built. FINISH=1 draws every part as finishes.toml says, the one
# hand-edited file that gives the parts of this project what they look like.
picture: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) picture KEY="$(KEY)" VIEWS="$(VIEWS)" UP="$(UP)" CUT="$(CUT)" COLOUR="$(COLOUR)" FINISH="$(FINISH)"

# What a plane cuts of a part or an assembly, as a drawing in millimetres: CUT=+y is the middle seen from +Y,
# CUT=-x=12.5 the plane X = 12.5 seen from -X.
section: mechanical-cad
	@$(MECHANICAL_CAD_MAKE) section KEY="$(KEY)" CUT="$(CUT)" UP="$(UP)" FINISH="$(FINISH)"

# The scene the scripts below and the manual read, flattened from references/ into the ignored
# .cache/reference-scene/.
reference-scene: mechanical-cad
	guix shell --pure -m manifest.scm -- python3 -B assembly/reference_scene.py --mechanical-cad "$(MECHANICAL_CAD)"

site:
	$(GUIX_SHELL_SITE) -- mkdocs build --strict --site-dir "$(SITE_DIR)"

site-serve:
	$(GUIX_SHELL_SITE) -- mkdocs serve

# Regenerate the site pages from the published manual package (publish_manual.py does this too).
site-pages:
	python3 assembly/site_pages.py

# Project data derived from the accepted CAD snapshot and assembly/build-scope.json.
phase-parts-list:
	guix shell --pure -m manifest.scm -- python3 assembly/phase_parts_list.py

draft-instructions:
	guix shell --pure -m manifest.scm -- python3 assembly/draft_instructions.py

# Curated materials file beside the STEP references: refreshes CAD claims, keeps curated rows.
materials-manifest:
	python3 assembly/materials_manifest.py
