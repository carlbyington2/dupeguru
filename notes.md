# Why this fork?

The Fedora package is built from the fedora-build branch of
https://github.com/carlbyington2/dupeguru. The upstream should be
https://github.com/arsenetar/dupeguru but that version is almost
dormant. The last release was four years ago, and there are many
critical outstanding pull requests that have not been merged.

## Merged pull requests

This branch is a fork of https://github.com/arsenetar/dupeguru with
the following pull requests merged:

* PR1395 - core: guard copy_or_move when no location path matches dupe parent
* PR1393 - Set the application DesktopFileName
* PR1392 - Port to PyQt6
* PR1390 - Add StartupWMClass to desktop files to ensure DupeGuru icon is shown in launcher. Background:
* PR1368 - perf: configurable scan speed for picture mode (up to 16x faster)
* PR1365 - Fix SQL injection in cache modules
* PR1364 - Fix XXE vulnerabilities in XML parsing
* PR1363 - Fix command injection in Custom Command
* PR1238 - updated polish translation
* PR1207 - Update french translation
* PR1134 - I18n: Update Russian language
* PR1417 - move code into dupeguru namespace for fedora build
* PR1410 - fix: Don't crash on startup when a saved folder is unreachable
* PR1415 - Only treat files as hardlinks when the device matches too
* PR1416 - fix: Report a problem instead of crashing on relative copy/move
* PR1427 - feat: Add alphabetical and natural filename order criteria
* PR1428 - fix: Fully hash big files whose samples match before matching them
* PR1431 - fix: walk directories iteratively to avoid RecursionError during scans
* PR1432 - Fix picture scans crashing on incompatible cache schemas
* PR1435 - fix: Pick the same reference in every scan when files tie on every rule
* PR1436 - feat: Allow marking reference files, and confirm actions on them
* PR1437 - fix: Select the revealed file even in a folder Explorer has not listed
* git c16d627 - cleanup 2015 license change from BSD to GPLv3
* git 81ecf63 - cleanup packaging requirements, remove references to OSX cocoa
* git 788503e - remove reference to obsolete OSX cocoa version
* gunnerman1/dupeguru - git 1049ff5 - feat: Apply folder states to selected rows and add Windows release
* gunnerman1/dupeguru - git 1a0c435 - build: Enable portable settings
* gunnerman1/dupeguru - git 803f125 - build: Verify packaged Qt startup without visible window handles
* PR1441 - feat: Show a folder with a state set below it in orange
* PR1442 - feat: Pick several folders at once in Windows' folder dialog
* PR1443 - feat: Let keyboard shortcuts be changed, and give Add Folder one
* PR1444 - perf: Send marked files to the trash in batches when deleting
* PR1445 - perf: Re-prioritize by many folders without an exception per check
* PR1446 - feat: Count and sort the folders in the Re-Prioritize dialog
* PR1447 - feat: Add columns counting the files in each result's folder
* PR1448 - fix: Scroll lists and trees sideways with Shift and the mouse wheel
* PR1449 - perf: Send marked references to the trash in the same batches
* yyy-wqy/dupeguru - git 23d7f35 - add dialog to pick the language on first run
* yyy-wqy/dupeguru - git cccc776 - feat: add ZIP internal duplicate scanning
* PR1454 - fix: Keep marks and their counts right with a filter on
* PR1455 - perf: Keep large selections in the results fast
* git 47b9ea0 - Named variable localization and proper plural forms
* PR1458 - feat: Sort the duplicates within each group
* PR1461 - fix: Keep the saved columns when a table never got its view
* PR1462 - fix: List each file once when linked folders lead to it twice
* PR1463 - feat: Mark linked files in the results with a symbol
* PR1465 - Keep distinct files whose paths differ only by case
* git db354bc - perf: Group identical files in Contents scans without a match per pair
* git d29eb78 - fix: Never match files whose digests couldn't be read
* git 9d22a4e - perf: Group pictures with the same EXIF timestamp without a match per pair
* git 42eb82e - perf: Match files with the same words once in word-based scans
* git 032eb39 - fix: Score a pair of names the same whichever comes first
* git cc4fb5c - perf: Commit the hash cache's writes together
* git e41b6c7 - perf: Commit the picture cache's writes together
* git 1d516b2 - perf: Compare only pictures that can match in picture blocks scans
* git 71d2626 - fix: Fill the progress bar during picture blocks scans
* git 0d813ff - feat: Move the progress of Contents scans file by file
* git beec8b1 - fix: Let the matching of a scan move the progress bar to its end
* git 4e5beac - feat: Count the files checked in the progress message of Contents scans
* git a57aa11 - fix: Clear the picture caches of every prescale setting
* git cf4623e - fix: Compute the right blocks for pictures of orientations 5 and 7
* git a301e80 - fix: Don't crash when quitting with Ctrl-C or SIGTERM
* git 59a09e0 - fix: Stop the workers of a Picture scan that is cancelled
* git f919d9d - fix: Stop analyzing pictures when a Picture scan is cancelled
* git 7b2d9c9 - feat: Count the cached pictures in the analysis of a Picture scan
* git a665a76 - fix: Don't move the progress bar back at the end of a step
* git f548c78 - fix: Don't finish a scan that the user cancelled
* git aa96ffe - feat: Share the progress of scans by the time their steps take
* git 5c3c367 - feat: Tell what cancelling a job really loses
* git 828c6d5 - fix: Remove the files already deleted or moved when it's cancelled
* git 7b2d9c9 - feat: Count the cached pictures in the analysis of a Picture scan
* git 0f1d06e - feat: Tell when the results of a scan are incomplete
* git 8e55068 - fix: Purge any number of pictures from the picture cache
* git d7993e7 - feat: Scan HEIC, AVIF, JPEG XL, raw and larger pictures
* git 252dad5 - fix: Don't remove image data from the icons when building
* git 8af1e4c - fix: Start dupeGuru when it's installed with pip
* git 953e8cb - build: Require Python 3.12 everywhere
* git e843ce0 - build: Move the package details to pyproject.toml
* git 963ed7d - build: Allow Python 3.15
* git 4acee77 - fix: Include the translations and help when installed with pip
* git f6e5fdc - feat: Remove the check for updates
* git 29a811c - fix: Show the logo in the About box and as the window icon
* git 6aa2ab6 - fix: Find the translations and help in every package
* git d002ec0 - build: Take the dependencies from pyproject.toml everywhere
* PR1505 - Fall back to serial picture matching when worker creation is denied


## Other changes

In addition to those changes, this fork has a lot of packaging and
documentation cleanup. There are now github workflows to build
(debian, macos, windows) packages, and also standalone native scripts
to do the same.

All the locale translations and help files have been updated and
reviewed by Claude Opus 5.5.

The Ubuntu/debian changelog, created by
`dupeguru/hscommon/build.py/build_debian_changelog()`, needs an author
field, and that was left as `Virgil Dupras <hsoft@hardcoded.net>` in
honor of the original author, even though that email and domain name
no longer exist. A new maintainer field in `dupeguru/core/__init__.py`
is used to avoid hardcoding that in multiple places.


## Other forks

Other github dupeguru forks with recent activity that I might
think of merging here:

* eugenesan / dupeguru - six major proposed updates; the image comparison update looks promising

* greeng3/dupeguru - 43 commits ahead, released as 5.1.1, adds Windows code signing and MacOS signing & notarization.

* haggyroth/dupeguru - 350 commits ahead, a very large update, released as 4.21.0

* Ikkoru/dupeguru - all the changes have been submitted as PRs to arsenetar and merged here.

* kenny-ish/dupeguru - only one fix, seems to be an independent duplicate of PR1432

* manrajidevi91/dupeguru - A web/server based project, not a desktop app.

* marcmy/dupeguru - 70 commits ahead, needs to be considered.

* nedy13/dupeguru - 43 commits ahead, another one that was frustrated with arsenetar. Renamed to dupegurux and released as 4.4.3

* Tzahreddin/dupeguru - only one fix here, submitted as PR1420 to arsenetar. I don't understand the implications of this change well enough to merge it.

* usermo7amed/dupeguru-fedora - building for Fedora 44. We don't need this one, since dupeguru is now in the official Fedora repos.

* yyy-wqy/dupeguru - Adds a dialog to select the language on first run, and .zip internal duplicate scanning. Both have been merged here.
