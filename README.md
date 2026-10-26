# Team-M6---ListenBrainz
Project for DSO 576 on ListenBrainz

## Run the app

Adopted from the professor's `USC-DSO-576-PS/project-prof-build-M6` build.
The prepared dataset is included, so a fresh clone can run without downloading
raw data. Use the team's own environment:

```powershell
cd ~/dso576/team-project
uv sync --locked
uv run streamlit run dashboard.py
```

In the sidebar, type an artist under **Search artists**, then select it under
**Artists**. Search matches are case-insensitive and capped at 50, ordered by
total plays; selections remain available when the search changes. Choose dates
and open **Top 10 listeners** for account detail.

The bounded picker implements Derek Wu's CR-03. The original picker sent all
226,711 artist keys to the browser and crashed with a stack overflow.
Automated tests cover the bounded options, literal search, selection retention,
and the existing dashboard flow. Amyle also confirmed the artist picker works
in the browser on 2026-10-25.

```powershell
cd ~/dso576/team-project
uv run pytest -q
```

See `PROF_BUILD_README.md` for data preparation and metric definitions.
`BUILD_REPORT.md` documents the professor's original build before the picker fix.
