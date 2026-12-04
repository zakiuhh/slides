# Repository-specific agent workflow

For every requested change in this repository:

1. Increment the patch component in `VERSION` unless the user specifies a different version bump.
2. If skill instructions or supporting assets changed, rebuild `dist/slides.SKILL` with `scripts/package-claude-skill.ps1` before release.
3. Run the relevant validation and inspect the working tree. Keep unrelated user changes out of the commit.
4. Commit the task changes, including the version bump, with a concise imperative subject.
5. Push the commit to `origin main` without force-pushing. The GitHub Actions release workflow creates the `v<VERSION>` tag and release; report if credentials or CI prevent that from happening.

The release action skips a version that already has a release, so every push intended to publish a change needs a new `VERSION` value.
