# Install `motionai`

`motionai` is a portable Agent Skill: its entry point is this folder's `SKILL.md`, and its assets/scripts are referenced by relative paths. A hosted GitHub repository does not install itself when a link is pasted into a chat. Install the folder through the agent's skill installer or place it in that agent's supported skills directory.

## Claude Code and Codex

From a project root, clone or copy this whole repository into both skill locations as appropriate:

```text
.claude/skills/motionai/SKILL.md
.agents/skills/motionai/SKILL.md
```

Keep all neighboring folders (`scripts/`, `SFX/`, `styles/`, `references/`, etc.) alongside `SKILL.md`. For personal installs, Claude Code uses `~/.claude/skills/motionai/`; Codex uses `~/.agents/skills/motionai/`. Restart or refresh the agent session if it does not discover a newly added skill.

## Cross-agent installer

The open-source `skills` CLI can install skills from GitHub for supported agents. Publish the skill as a named folder containing `SKILL.md`, then run this from the target project (replace the placeholder with the actual GitHub owner/repository):

```bash
npx skills add <owner>/<repository> --skill motionai -a claude-code
npx skills add <owner>/<repository> --skill motionai -a codex
```

This installer currently requires Node.js 22.20 or newer. Check `npx skills --help` and its supported-agent list for current identifiers. Agent support and install paths vary; the skill files themselves remain portable, but no one installer can activate them in every agent product. For agents not listed by the installer, place the complete folder in that agent's documented skills directory.

## Dependencies

The basic inspection, SFX lookup/mixing, and QC helpers need Python 3.10+ plus the packages listed in `scripts/setup_env.py`, and `ffmpeg`/`ffprobe`. TinyASR is a separate optional dependency used for speech transcription:

This repository's binary audio/video assets are tracked with Git LFS. Install Git LFS before cloning, then fetch the media objects so the reference clips and SFX are real files instead of pointer stubs. The SFX catalog currently describes about 1.86 GB of local audio; check hosting/account limits before publishing the full library. If distributing a reduced pack, update the catalog and docs so the listed paths match what is actually present.

```bash
uv tool install --python 3.12 --no-build tinyasr
```

Or install it inside a Python 3.12+ environment:

```bash
python -m pip install --only-binary=:all: tinyasr
```

The first transcription can download the selected model and voice activity model. The transcription helper accepts local audio/video only; it does not fetch URLs.

## Try it

```bash
python scripts/setup_env.py
python scripts/inspect_references.py
python scripts/transcribe_tinyasr.py input.mp4 --out project/transcript --model en --language en
```

Then review `project/transcript.txt` and `project/transcript.json` before using the transcript in the edit.
