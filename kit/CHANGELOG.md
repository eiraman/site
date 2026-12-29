<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: Apache-2.0
-->

# Changelog of the Eiraman kit

All notable changes to the Eiraman kit (`kit/eiraman-kit.zip`, served at eiraman.tech) are documented in this
file. The format is based on [Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow
the rules in [community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md). The kit
version is `KIT_VERSION` in `generator/build.py` and `kit.version` in `manifest.json`.

The kit is built by the generator of this repository, and its history up to now is told in the changelog of
the repository, [CHANGELOG.md](../CHANGELOG.md): for the earlier and the joint history of the kit and the
site, read that file. This file starts with the entries below, which are extracted from it (Change Request
CR-025, decision D-VER-2). A kit change that is released together with a site change appears in both files.

The kit has its own line, which continues the 0.3.x copies named in the licence notice (`LICENSE.md` in the
kit): up to 0.3.x the kit was distributed under CC BY-NC-ND 4.0 and MIT, and those copies are not described
here. The entries record what the repository changelog states about the kit; where it does not say, the entry
says so.

## [Unreleased]

## [0.16.0] - 2026-12-28

Site 0.17.0 (see [CHANGELOG.md](../CHANGELOG.md)). Change Request CR-061 of the method project. MINOR (VERSIONING §2.4): the kit carries a new obligation and a new refusal of a tool. The kit bundles the Guide 1.0.0-rc.10 (+it.1) and the registry 0.17.0 (AI Coordinator 0.26.0 with `passo.py` 0.12.0; AI Manager 0.10.0; the other profiles, the profile template and Wire unchanged); sha256 `a8a8d212d51ef2ff08463e0db71f4912f996471de883b37a43320840e1b8f1dd`. The pins are the published commits of eiraman/guide 1.0.0-rc.10 (`b6ab23f`) and eiraman/role-profiles 0.17.0 (`3416943`). No benefit is claimed.

### Changed
- The kit content comes from the two pinned inputs; the generator (`build_kit`) and the start prompt of `LEGGIMI.md` are unchanged. No file is added or removed: 20 of the 237 files change (`AVVIO.md`, `CONTROLLORE.md`, `QUALIFICAZIONE.md`, `RIFERIMENTO.md`, `STATO.md`, four cards in `schede/`, `tools/passo.py`, `tools/registra_agente.py`, the two Guide files and seven files of `role-profiles/` and `controllore/`).
- New in the kit: the approval of the first mandate, the matters that the mandate reserves to the Human Manager and the acceptance or rejection of the result always reach the Human Manager; the AI Manager does not decide them in their stead. `passo.py` refuses the first approval of the mandate without the person's words (words made of spaces only are refused too); it does not check that the words are the person's. Only the first mandate is reserved: later changes are decided by the AI Manager, except a higher spending cap and any change of what was asked or of the security chosen. Outside that approval the rule rests on the profile texts: no tool recognises a reserved matter or records the acceptance of the result. Not tried on a real project.
- Compatibility, as the registry states it: a project whose mandate is already approved goes on; a project waiting at step 5 needs the person's words to approve.
- `manifest.json`, `kit.bundled`: `registry` 0.17.0, `ai_coordinator_profile` 0.26.0, `guide` 1.0.0-rc.10, `guide_it` 1.0.0-rc.10+it.1.

## [0.15.0] - 2026-12-18

Site 0.16.0 (see [CHANGELOG.md](../CHANGELOG.md)). Change Requests CR-057, CR-058 and CR-059 of the method project. MINOR (VERSIONING §2.4): the kit carries new obligations in the profiles and new behaviour of the tools. The kit bundles the Guide 1.0.0-rc.9 (+it.1) and the registry 0.16.0 (AI Coordinator 0.25.0 with `passo.py` 0.11.0 and `vista_manager.py` 0.6.0; AI Manager 0.9.0; Wire 0.7.0; profile template 0.4.0; the other profiles, `registra_agente.py` 0.6.0 (docstring only) and `valida_wire.py` 0.7.0 unchanged); sha256 `17753156…`. The pins are the published commits of eiraman/guide 1.0.0-rc.9 (`784bede`) and eiraman/role-profiles 0.16.0 (`23b676c`). No benefit is claimed.

### Changed
- The kit content comes from the two pinned inputs; the generator (`build_kit`) and the start prompt of `LEGGIMI.md` are unchanged. No file is added or removed: the registry changes 28 existing files and no file of the kit is new. New in the kit through the registry: the AI Manager sorts the findings of a review (three classes of severity, four choices, a record with law and reason, a list of the deferred findings in the Manager View) and may have a package closed with a deferred or ignored finding by recording the choice (CR-057); the dependency map, the list of impacts in the order of the builder and the completeness and consistency check before a package closes, which `passo.py` requires (CR-058); and the thirteen lessons of CR-059: the reviewer gives findings and a third decides, the expected result in the profile template, the history of the rounds and the stop condition, removing before adding, a check that a finding is grounded, one rule in one place, a message that fails the form check keeps its content (Wire rule 8), a tool for every action in an order, the check before the cap on rounds, a profile tried on cases before it is applied, one check and one release at the third correction, the shared project sheet `eiraman/progetto.md`, and the state of a delegated work read from files and the register. Of the thirteen lessons only one touches a tool (every finding cites the point of the product and the criterion); the others are carried by the texts and the tools do not check them. The new behaviour was tried on a scratch project only, not on a real one. Details in `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit.
- Compatibility, as the registry states it: the existing profiles do not have the section "Risultato atteso" yet, and until they do the order to a producer points to an example; a project already open needs the dependency map and an impact list before the next order of a construction package that is still open, and writes `eiraman/progetto.md` at its next construction package.
- `manifest.json`, `kit.bundled`: `registry` 0.16.0, `ai_coordinator_profile` 0.25.0, `guide` 1.0.0-rc.9, `guide_it` 1.0.0-rc.9+it.1.

## [0.14.0] - 2026-12-06

Site 0.15.0 (see [CHANGELOG.md](../CHANGELOG.md)). Change Requests CR-053, CR-054 and CR-055 of the method project. MINOR (VERSIONING §2.4): the kit carries new tools and new tool behaviour. The kit bundles the Guide 1.0.0-rc.8 (+it.1) and the registry 0.15.0 (AI Coordinator 0.24.0; AI Manager 0.8.0; AI Scrum Master 0.5.0; every profile with the new field `lettura`; Wire 0.6.1; `passo.py` 0.10.0, `registra_agente.py` 0.6.0, `fine_turno.py` 0.5.0, new `lettura.py` 0.1.0 and `memoria.py` 0.1.0; `valida_wire.py` 0.7.0 unchanged); sha256 `9b153c84…`. No benefit is claimed. CR-055 was tested with simulated environment events only.

### Added
- `tools/lettura.py` 0.1.0 (CR-053): checks the reading maps, prints the block of a map and has a self-test. `passo.py --ordine` writes the map of the role in `eiraman/lettura/` and cites it in the work order. Every `profilo.json` in `role-profiles/` carries the field `lettura`.
- `tools/memoria.py` 0.1.0 (CR-055): the working memory of the AI Manager and of the AI Coordinator in `eiraman/memoria/`, and the two hooks that save it before the environment summarises a long session and give it back afterwards.

### Changed
- The kit content comes from the pinned registry; the generator (`build_kit`) and the start prompt of `LEGGIMI.md` are unchanged. New in the kit through the registry: ready Work Packages with declared, disjoint files start together; the verifications of a candidate start together with one correction round; a rejection carries the class of the defect, and the second rejection on the same class requires a change of approach (CR-054); a rejected start gets the exact command; the end of every agent run is recorded (hook `SubagentStop`); a long context no longer asks for a restart, which stays for a lost or broken session (CR-055). Details in `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit.
- `.claude/settings.json` comes from `controllore/claude-settings.json` of the registry 0.15.0, with the hooks `SubagentStop`, `PreCompact` and `SessionStart` (filter `compact`) added. It also sets `autoCompactWindow` 200000 and denies Edit and Write on `eiraman/memoria/**`.
- `permessi.py` protects `eiraman/memoria/` and `eiraman/ambiente.jsonl` against Bash writes, also inside `bash -c`; `consumi.py` reports the summaries per session; `STATO.md`: example `limiti.soglia_contesto` 100000 (existing projects keep their value) and the new field `pacchetti[].file`; `controlla_messaggio.py`: docstring only.
- `manifest.json`, `kit.bundled`: `registry` 0.15.0, `ai_coordinator_profile` 0.24.0 (the Guide fields are unchanged).
- Not in the kit: `controllore/lettura.json` of the registry (the reading map of the AI Coordinator, checked by the registry CI; `AVVIO.md` does not list it).

## [0.13.0] - 2026-12-06

Site 0.14.0 (see [CHANGELOG.md](../CHANGELOG.md)). Change Request CR-052 of the method project. MINOR (VERSIONING §2.4): the kit carries a new form of a document and new tool behaviour. The kit bundles the Guide 1.0.0-rc.8 (+it.1) and the registry 0.14.0 (AI Coordinator 0.23.0 with `vista_manager.py` 0.5.0; AI Manager 0.7.0; the other profiles, `passo.py` 0.9.0, `registra_agente.py` 0.5.0, `valida_wire.py` 0.7.0 and Wire 0.6.0 unchanged); sha256 `4705223f…`.

### Changed
- The kit content comes from the pinned registry; the generator (`build_kit`) and the start prompt of `LEGGIMI.md` are unchanged. New in the kit through the registry: the Manager View has two sections only, "In evidenza" (one to four items ranked by value) and "Il resto in breve" (at most 300 words); the full list moves to the history file `eiraman/vista/storico.md`, always linked from the View; `tools/vista_manager.py` refuses a View out of form (nothing is written), lays out `storico.html`, and still lays out a View in the previous form with a notice (details in `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit).
- `manifest.json`, `kit.bundled`: `registry` 0.14.0, `ai_coordinator_profile` 0.23.0 (the Guide fields are unchanged).

## [0.12.0] - 2026-12-05

Site 0.13.0 (see [CHANGELOG.md](../CHANGELOG.md)). Change Request CR-047 of the method project. MINOR (VERSIONING §2.4): the kit carries new obligations in the profiles and tools of the registry. The kit bundles the Guide 1.0.0-rc.8 (+it.1) and the registry 0.13.0 (AI Coordinator 0.22.0 with `passo.py` 0.9.0, `registra_agente.py` 0.5.0 and `valida_wire.py` 0.7.0; AI Manager 0.6.0; Wire 0.6.0; AI Scrum Master 0.4.2). The pins are the commits of `eiraman/guide` and `eiraman/role-profiles` published with this release (publication order: guide, role-profiles, site).

### Changed
- The kit content comes from the pinned Guide and registry; the generator (`build_kit`) and the start prompt of `LEGGIMI.md` are unchanged. New in the kit through the registry: the handover abstracts in the order of the agents that continue, the lessons register, review criteria before construction, regression set and limit of correction rounds, the proof of test isolation before a trial build, the object of a review order, the staffing check at the close of Design, and the rule on when the AI Manager writes to the Human Manager (details in `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit).
- `manifest.json`, `kit.bundled`: `guide` 1.0.0-rc.8, `guide_it` 1.0.0-rc.8+it.1, `registry` 0.13.0, `ai_coordinator_profile` 0.22.0.

## [0.11.0] - 2026-11-28

Site 0.12.0 (see [CHANGELOG.md](../CHANGELOG.md)). The kit bundles the Guide 1.0.0-rc.7 (+it.1) and the registry 0.12.0 (AI Coordinator 0.21.6, AI Manager 0.5.3). The kit behaviour is the one of the changes below (D-041-I: none added in the integration).

### Changed
- `LEGGIMI.md` (generator `build_kit`, Change Request CR-035): the start prompt makes the session the AI Manager (`role-profiles/governo/manager-ai/PROFILO.md`), with the perimeter «Lavori nella cartella del progetto e nelle copie locali del framework» and `python3 tools/passo.py --sessione-manager`; the «Stato» paragraph names the new environment blocks (`tools/controlla_messaggio.py`, `tools/permessi.py`) and says the Manager View is the AI Manager's. The kit carries the profile `manager-ai` and the new tool `permessi.py` through the existing walk of the registry and of `controllore/tools/`; `KIT_VERSION` 0.11.0 is set by the candidate 0.12.0 of the site (CR-041); the pins are updated at publication.
- Independent review of CR-035: the start prompt says that `passo.py --sessione-manager` writes both ids of the session; the kit carries `vista_manager.py` 0.4.1 (documents page), `permessi.py` 0.1.1 and `governo/manager-ai` 0.1.1.

## [0.10.0] - 2026-11-27

Change Requests CR-029 and CR-031, decisions D-IT-1 and D-031: the kit carries The Eiraman Guide 1.0.0-rc.6, the
reference of the method, and no longer the specification 0.3; the registry is 0.11.0 and the AI Coordinator
profile is 0.13.0, which now reads the Guide itself. MINOR: kit content changes (VERSIONING §2.4). Released with
the site 0.11.0 ([CHANGELOG.md](../CHANGELOG.md)). Not yet released: the version was prepared in two candidates
(Guide 1.0.0-rc.5 with registry 0.8.0, then this one) and only this one is the release.

### Added

- `guide/EIRAMAN-GUIDE.md`: The Eiraman Guide 1.0.0-rc.6, English, canonical, from the guide commit in
  `guide.ref`. `guide/EIRAMAN-GUIDE.it.md`: the curated Italian translation 1.0.0-rc.6+it.1.
- The `CHANGELOG.md` files of the registry (decision D-VER-2, registry 0.11.0): 62 in the zip, namely 60 in the
  folders of the profiles and of the families under `role-profiles/`, `role-profiles/CHANGELOG.md` (the registry) and
  `controllore/CHANGELOG.md` (the AI Coordinator profile). They belong in the kit because they are part of the artifacts of the registry, because the
  profile of the AI Coordinator and the registry cite them (a kit without them would hold references to files that
  do not exist) and because a user must be able to tell which version of a profile is in use and what changed. They
  are text files and add little to the size of the zip. The changelog of the kit itself (this file) stays outside it.
- `LEGGIMI.md`: a line on where the change histories are.
- `manifest.json`, `kit.bundled`: `guide` 1.0.0-rc.6, `guide_it` 1.0.0-rc.6+it.1 (the version of the translation,
  no longer a flag), `registry` 0.11.0, `ai_coordinator_profile` 0.13.0.

### Removed

- `framework/Eiraman.md`, the Italian specification 0.3: it is historical, non-normative and superseded by the
  Guide. The historical text stays on the site (`specifica.html`) and in the `guide` repository (`history/`).

### Changed

- `LEGGIMI.md` and the start prompt: the sentence that told the AI Coordinator to follow the Guide if the profile
  cited the specification 0.3 is gone, because the profile 0.13.0 reads `guide/EIRAMAN-GUIDE.md` and no longer
  cites `framework/Eiraman.md`; `LEGGIMI.md` keeps one neutral line (the specification 0.3 is historical and not in
  the kit). The kit's `AVVIO.md` (from the registry) reads `guide/EIRAMAN-GUIDE.md`, as the start prompt does.
- `LICENSE.md`: the Guide texts are in `guide/`, no longer in `framework/`; `LEGGIMI.md` cites Guide §13 for the
  qualification of the profiles.
- Start prompt (published on the site "Come si usa", with the SHA-256 of the zip): "Leggi CONTROLLORE.md e
  guide/EIRAMAN-GUIDE.md".

## [0.9.0] - 2026-11-26

The registry is 0.8.0 and the AI Coordinator profile is 0.7.0. A first candidate of this version followed
registry 0.7.0 and was never published. MINOR. Source: [CHANGELOG.md](../CHANGELOG.md), 0.9.0.

### Changed

- The AI Coordinator profile fixes the order of the steps of a project, requires a recorded phase check before
  any Work Package that builds the product and forbids skipping or reducing a mandatory phase on its own
  choice; `STATO.md` and `tools/vista_manager.py` add the phase of each package and an automatic bad news when
  build work starts with Discovery or Design and planning not closed.
- The Design Thinking Facilitator profile (0.5.0) and the AI Coordinator profile carry the engagement brief of
  Discovery; the AI Reviewer profile (0.3.0) checks the phase check. Details in the registry changelog,
  entries 0.7.0 and 0.8.0.
- The AI Coordinator states the applicability gate in full: a project whose class exceeds the qualified level
  of the adopter does not start (Guide §14). An adoption at level 0 cannot start a project of class 1 or 2;
  with the kits up to 0.8.1 such projects started after a decision of the Human Manager.

## [0.8.1] - 2026-11-26

The registry is 0.6.1 and the AI Coordinator profile is 0.5.1 (CR-010). PATCH. Source:
[CHANGELOG.md](../CHANGELOG.md), 0.8.1.

### Changed

- The bundled files that change are those listed in the registry changelog, entry 0.6.1: the AI Coordinator
  profile, `_seniority/SENIORITY.md`, five family files, two profiles and the registry changelog.

## [0.8.0] - 2026-11-26

The registry is 0.6.0 and the AI Coordinator profile is 0.5.0, aligned to The Eiraman Guide 1.0.0-rc.3
(CR-007, CR-010). MINOR, because the bundled registry and the bundled AI Coordinator profile have a MINOR,
marked breaking in the registry changelog. A candidate that followed registry 0.4.2 with kit 0.7.1 (Wave
GOV-01) was never published; this entry replaces it. Source: [CHANGELOG.md](../CHANGELOG.md), 0.8.0.

### Changed

- `STATO.md` and `tools/vista_manager.py` are those of the AI Coordinator profile 0.5.0;
  `role-profiles/governo/FAMIGLIA.md` is 0.2.3; `role-profiles/README.md` names Governance & Assurance. The
  changes of the bundled files are in the registry changelog, entries 0.5.0, 0.5.1 and 0.6.0.

### Known gaps

- The kit ships specification 0.3 as `framework/Eiraman.md` and does not contain the Guide. The AI
  Coordinator profile in the kit says on which rules it prevails over the specification.

## [0.7.0] - 2026-11-26

The registry is 0.4.1 (CR-004, CR-005, CR-006). MINOR. Source: [CHANGELOG.md](../CHANGELOG.md), 0.7.0.

### Added

- The folders of the four new reviewer profiles under `role-profiles/governo/`:
  `revisore-architettura-cloud`, `revisore-architettura-applicativa-dati`, `revisore-test-qualita` and
  `revisore-legale-compliance`.

### Changed

- `CONTROLLORE.md` is the AI Coordinator profile 0.4.2 (was 0.4.1); `role-profiles/governo/FAMIGLIA.md` is
  0.2.1 (was 0.2.0); `role-profiles/README.md` follows the registry 0.4.1.

## [0.6.0] - 2026-11-26

The registry is 0.3.0. MINOR. Source: [CHANGELOG.md](../CHANGELOG.md), 0.6.0.

### Added

- `role-profiles/governo/revisore-sicurezza/` and `role-profiles/governo/revisore-privacy/`.

### Changed

- `CONTROLLORE.md` is the AI Coordinator profile 0.4.1 (was 0.4.0); `role-profiles/governo/FAMIGLIA.md` is
  0.2.0 (was 0.1.0); `role-profiles/README.md` follows the registry 0.3.0.

## [0.5.0] - 2026-11-26

The registry is 0.2.0. The kit still contains no validator or activation tools (those of the tools repository). MINOR. Source: [CHANGELOG.md](../CHANGELOG.md), 0.5.0.

### Added

- `role-profiles/governo/FAMIGLIA.md` and `role-profiles/governo/revisore-ai/` (the AI Reviewer profile), and
  the templates `role-profiles/_modello/business-analyst/` and `role-profiles/_modello/user-persona/`.

### Changed

- `CONTROLLORE.md` is the AI Coordinator profile 0.4.0 (was 0.3.0); `AVVIO.md` adds the paragraph on setting
  up the AI Reviewer.
- `role-profiles/README.md` and the files of the family `analisi-funzionale` (`FAMIGLIA.md`,
  `analista-funzionale`, `facilitatore-design-thinking`, `utente-simulato`) follow the registry 0.2.0.

## [0.4.0] - 2026-11-25

The first kit under the open licences, deployed during the restricted launch of 25 November 2026. The version
label of the kit was recorded in the generator on 26 November 2026 (repository changelog, 0.4.1); the kit
bytes did not change between that deployment and 0.4.1. Source: [CHANGELOG.md](../CHANGELOG.md), 0.4.0 and 0.4.1.

### Changed

- `LICENSE.md` and `LEGGIMI.md` state the new licences: Guide texts CC BY-SA 4.0, Role Profiles and AI
  Coordinator profile texts CC BY 4.0, code Apache-2.0; name and logo are trademarks outside these licences.
- The AI Coordinator profile ships as a draft, not qualified.

The repository changelog does not list the other files of this kit, nor its file count; the entry gives only
what it names. The manifest `kit` object (path, version, `bundled`) was added with the site 0.4.1.
