# Changelog

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.1 — continued implementation

- Added id > 0 boundary validation to validate_shots() in app/main.py
  - Ensures shot ids are positive, consistent with frontend ShotList component expectations
  - The frontend ShotList and test_integration_full_stack() both assert shot["id"] > 0
  - Previously, validate_shots() checked duration > 0, non-empty transition/theme, but did not verify id > 0
  - Regression protection: prevents invalid shot data from reaching the Remotion pipeline

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint
## 1.4.1 — continued implementation

- Enhanced validate_shots() in app/main.py with boundary validation:
  - Checks duration > 0 (prevents zero/negative durations in Remotion pipeline)
  - Checks non-empty transition and theme strings
- Added test_shots_boundary_validation() in tests/test_app.py
  - Regression test for shot data boundary invariants
- All 5 tests pass (4 original + 1 new boundary validation test)

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.1 — continued implementation

- Added 6th shot ("Outro Group Photo Launch", theme "outro-group-photo-launch") to SHOTS list in app/main.py
- Updated integration test (tests/test_integration.py) to expect 6 shots
- All 4 tests pass (test_app.py and test_integration.py)

## 1.2.1 — work-in-progress checkpoint

- Added integration tests for full stack (backend /api/shots → React ShotList)
- Backend /api/shots endpoint confirmed with 5 recipe cards and schema validation
- Health endpoint test passes
- Shot data validation ensures Remotion pipeline consistency

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.1 — work-in-progress checkpoint

- Added ShotList React component fetching shots from `/api/shots` endpoint
- Backend `/api/shots` endpoint confirmed with 5 recipe cards
- Health endpoint test passes

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.1 — feature update

- Added sample shot data to `/api/shots` endpoint (5 recipe cards with titles, durations, transitions, and themes)

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.
