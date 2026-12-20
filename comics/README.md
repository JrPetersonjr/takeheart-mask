# TakeHeart Comics

- `issue-001/` is Issue #001, *Detention of the Mind: The Last Honest MC*.
  - `SCRIPT.md` is the readable script: cover plus 17 pages, panel by panel.
  - `issue.json` is the same script as data (pages, panels, captions, characters, poses) for the comic creator.
  - `index.html` draws rough page layouts from `issue.json` in the browser.
- `tools/build_issue_001.py` rebuilds `issue.json` and `SCRIPT.md`: `python3 comics/tools/build_issue_001.py comics/issue-001`

Every caption is Johnny's origin story text, word for word and in order. Pose names are placeholders until they are mapped to the comic creator's own presets.
