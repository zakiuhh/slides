# Repository-specific agent workflow

For every requested change in this repository:

1. Increment the patch component in `VERSION` unless the user specifies a different version bump.
2. If skill instructions or supporting assets changed, rebuild `dist/slides.SKILL` with `scripts/package-claude-skill.ps1` before release.
3. Run the relevant validation and inspect the working tree. Keep unrelated user changes out of the commit.
4. Commit the task changes, including the version bump, with a concise imperative subject.
5. Push the commit to `origin main` without force-pushing.
6. Do not publish a release automatically. The release workflow is manual-only; run it only when the user asks to publish. It creates the `v<VERSION>` tag/release and includes linked commit subjects since the previous release; report if credentials or CI prevent that from happening.

The release action skips a version that already has a release, so each manual release needs a new `VERSION` value.
