# Notes for agents working in this repo

This repo is (or will be) **public**. Treat every committed file and every commit as published.

## Layout

See the top-level `README.md`. One folder per project, copied from `_template/`:
`src/` (source of truth), `out/` (generated STL), `print/` (Bambu `.3mf`), `ref/` (photos, drawings),
`README.md` (goal, key measurements, revision log, settings that worked, next steps).
Superseded outputs go in `out/old/` and `ref/old/`. Add new projects to the index table in the top-level README.

## Commits

- Commit as **dirkraft-agents**, set repo-locally (never touch global git config):
  `user.name = dirkraft-agents`, `user.email = 335310854+dirkraft-agents@users.noreply.github.com`
- The owner's own identity, if ever needed, is `dirkraft <487920+dirkraft@users.noreply.github.com>`.
  Never use a personal email address in a commit.
- The agent shell on the owner's PC has no network, so agents can't push. Commit locally and tell the
  owner what to push.
- Git can't delete its own lock files in this folder unless deletion has been approved for the session.
  If a git command leaves `.git/*.lock` behind, get approval and remove it, or the owner's git will break.

## PII check before every commit

Check both the file **contents** and the file **metadata**. Things that have mattered or could:

| What | Where it hides | How to check / fix |
|---|---|---|
| Personal email | commit author/committer | `git log --all --format='%an <%ae> %cn <%ce>'`, noreply addresses only |
| GPS location, camera, timestamps, device name | JPEG/HEIC/PNG EXIF | `exiftool -a -G1 FILE`, strip with `exiftool -all= FILE` (or re-save via PIL without exif) |
| Faces, house, street, mail, screens in the background | photo content | look at every photo before committing |
| Author, title, software, creation info | PDF metadata | `exiftool FILE` or `pdfinfo FILE` |
| Username, file paths, printer serial | Bambu `.3mf` (it's a zip): `3D/3dmodel.model`, `Metadata/*.config` | `unzip -l` then inspect the XML/JSON; blank out identifying fields. **Exception:** `DesignerUserId` (the owner's Bambu/MakerWorld account ID) is OK to leave in. |
| Exporter name or paths | STL header (first 80 bytes) | `head -c 80 FILE` |
| Home directory paths, usernames, addresses, locations | comments in `.scad`/`.py`, READMEs | `grep -rnE '/home/\|/Users/\|C:\\\\\|@gmail\|@[a-z0-9-]+\.(com\|net\|org)' --exclude-dir=.git .` |

If PII is found in something already committed, removing it in a new commit is not enough: it stays in
history. Rewrite the history (e.g. `git filter-repo` / `git filter-branch`), tell the owner, and have them
force-push. Do this before the commit reaches a public remote whenever possible.

## Project-specific

- `faucet-spray-face`: parked. Rev 11 is the keeper; `src/spray_face.scad` holds Rev 12 (set `lip_depth`
  back to 1.0 for Rev 11). Changes are given by the numbered sheet (`ref/*_numbered.pdf`, "#13 → 45.5");
  keep the numbering stable and regenerate the sheet with each revision.
