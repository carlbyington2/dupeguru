Preferences
===========

**Word weighting:**
    See :ref:`word-weighting`.

**Match similar words:**
    See :ref:`similarity-matching`.

**Can mix file kind:**
    If you check this box, duplicate groups are allowed to have files with different extensions. If
    you don't check it, well, they aren't!

**Use regular expressions when filtering:**
    If you check this box, the filtering feature will treat your filter query as a
    **regular expression**. Explaining them is beyond the scope of this document. A good place to
    start learning it is `regular-expressions.info`_.

**Remove empty folders on delete or move:**
    When this option is enabled, folders are deleted after a file is deleted or moved and the folder
    is empty.

**Ignore files smaller than :**
    When this option is enabled, files smaller than the limit are ignored.

**Ignore files larger than :**
    When this option is enabled, files larger than the limit are ignored.

**Partially hash files bigger than:**
    Only used by the **Contents** and **Folders** scan types. Files bigger than this size are first
    compared by samples taken from a few places in them, so files that differ there are never read
    in full. This saves time on big files of the same size. Files whose samples match are still
    compared in full.

**Ignore duplicates hardlinking to the same file:**
    If this option is enabled, dupeGuru will verify duplicates to see if they refer to the same
    `inode`_. If they do, they will not be considered duplicates. (Only for OS X and Linux)

**Copy and Move:**
    Determines how the Copy and Move operations (in the Action menu) will behave.

* **Right in destination:** All files will be sent directly in the selected destination, without
  trying to recreate the source path at all.
* **Recreate relative path:** The source file's path will be re-created in the destination folder up
  to the root selection in the Directories panel. For example, if you added
  ``/Users/foobar/SomeFolder`` to your Directories panel and you move
  ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` to the destination
  ``/Users/foobar/MyDestination``, the final destination for the file will be
  ``/Users/foobar/MyDestination/SubFolder`` (``SomeFolder`` has been trimmed from source's path in
  the final destination.).
* **Recreate absolute path:** The source file's path will be re-created in the destination folder in
  its entirety. For example, if you move ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` to the
  destination ``/Users/foobar/MyDestination``, the final destination for the file will be
  ``/Users/foobar/MyDestination/Users/foobar/SomeFolder/SubFolder``.

In all cases, dupeGuru nicely handles naming conflicts by prepending a number to the destination
filename if the filename already exists in the destination.

**Custom Command:**
    This preference determines the command that will be invoked by the "Invoke Custom Command"
    action. You can invoke any external application through this action. This can be useful if,
    for example, you have a nice diffing application installed.

Write the program to run, followed by its arguments. There are 2 placeholders: **%d** and **%r**. They
will be replaced by the path of the selected dupe (%d) and the path of the selected dupe's reference
file (%r).

If several files are selected, the command runs once for each of them, one after the other. You can
keep using dupeGuru in the meantime. To compare several pairs of files side by side, invoke the
command for each pair separately. If you quit dupeGuru, the program that is running stays open, but
the command doesn't run for the remaining files.

If the path to your executable contains space characters, you should enclose it in "" quotes. The
placeholders work with or without quotes, even for paths that contain spaces. Here's an example
custom command::

    "C:\Program Files\SuperDiffProg\SuperDiffProg.exe" "%d" "%r"

dupeGuru runs the program itself, without a shell. Pipes (``|``), redirections (``>``), variables such
as ``$HOME`` and ``~`` don't work in the command. If you need them, run a shell and give it the paths
as arguments. On Linux and macOS, they are ``$1`` and ``$2`` in this example::

    sh -c 'diff "$1" "$2" > /tmp/diff.txt' sh %d %r

On Windows, put the commands in a PowerShell script, where the paths are ``$args[0]`` and
``$args[1]``::

    powershell.exe -ExecutionPolicy Bypass -File "C:\Scripts\compare.ps1" "%d" "%r"

Don't write **%d** or **%r** inside the commands that a shell runs, such as between the ``'`` quotes
of the first example. A file name can contain characters that the shell would take for commands.

.. _filter-hardness:

**Filter Hardness:**
    The threshold needed for two files to be considered duplicates. A lower value means more
    duplicates. The meaning of the threshold depends on the scanning type (see :doc:`scan`).
    Only works for :ref:`worded <worded-scan>` and :ref:`picture blocks <picture-blocks-scan>`
    scans.

**Tags to scan:**
    When using the **Tags** scan type, you can select the tags that will be used for comparison.

**Match pictures of different dimensions:**
    If you check this box, pictures of different dimensions will be allowed in the same
    duplicate group.

**Match pictures of different rotations:**
    If you check this box, pictures of different rotations will be allowed in the same
    duplicate group.

**Scan speed:**
    This controls how aggressively images are pre-scaled before comparing them.

* **Accurate (slow):** no pre-scaling, processes full-resolution images
* **Balanced (recommended):** pre-scale to 450px — good accuracy/speed trade-off
* **Turbo:** pre-scale to 150px — fastest, suitable for large collections

Keyboard Shortcuts
------------------

**View-->Keyboard Shortcuts...** lists every action with its shortcut and its default one. Click
a shortcut and press the keys to give the action another one; **Clear Selected** leaves the
selected action without one, and **Reset All to Defaults** puts every default back. dupeGuru
refuses two actions with the same shortcut, and remembers the changes for the next time.

.. _inode: http://en.wikipedia.org/wiki/Inode
.. _regular-expressions.info: http://www.regular-expressions.info
