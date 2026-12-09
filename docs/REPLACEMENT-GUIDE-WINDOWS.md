# Replacing the current GitHub repository (Windows)

This ZIP is a source snapshot, not a Git repository; it does not contain your `.git` history. To update the existing `radarmimo/Download-Center` repository while keeping its history:

1. Download and extract `RadarMIMO-Download-Center-v2.zip`.
2. Open your existing local clone of `Download-Center` (or clone it using GitHub Desktop first).
3. Make a backup copy of the current local folder.
4. Copy the contents of the extracted `Download-Center` folder into the existing local clone and allow files to be replaced.
5. **Do not delete the hidden `.git` folder** in the existing clone. The new ZIP intentionally does not include it.
6. Review the changed files in GitHub Desktop. Commit with a message such as `Introduce project-centric resource catalogue`.
7. Push to GitHub.
8. After reviewing the catalogue and rights status, create and push the tag `catalog-v1.0.0` to trigger the individual resource ZIP release.

The existing `MATLAB/`, `Python/`, `Qt C++/`, `Short Courses/`, `Talks/` and `Tutorials/` source paths have been retained to avoid breaking current folder links. No source project has been moved or renamed.

If you do not already have a local clone, use GitHub Desktop → File → Clone Repository → select `radarmimo/Download-Center`, then follow the copy/commit/push steps above.
