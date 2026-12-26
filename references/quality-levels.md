# Three-Layer Acceptance Reports

Keep these findings separate and state the exact inspection scope. Use the templates below for requested final-polish reports. During a read-only review, return findings without writing files.

## Technical QA

- Status: passed / warnings / failed
- PPTX package and page count:
- Script mapping:
- Placeholder, overflow, and structural audit:
- Protected-element comparison:
- Commands and output location:
- Remaining technical exceptions:

## Visual QA

- Status: passed / warnings / failed
- Render/open method:
- Pages reviewed full-size (and pages not reviewed):
- Crop, alignment, contrast, whitespace, table/chart findings:
- P0/P1 defects remaining:
- Remaining visual exceptions:

## Commercial QA

- Status: passed / warnings / failed
- Story-map and chapter-transition conclusion:
- Client-facing copy conclusion:
- Evidence, KPI, budget/scope/ownership boundary conclusion:
- Strongest alternative and evidence for preferring this choice:
- Written coverage vs live proof:
- Listener test (human / simulated first read / self-check / not run), version, unaided takeaway and doubt:
- Pitch hard gates G0–G6 status (passed / failed / untested / downgrade accepted by user), for competitive work:
- Red-team issue list (no AI simulated judge scores):
- Estimated duration vs actual rehearsal, playback and Q&A:
- Remaining commercial exceptions:

## Delivery status rule

| Combination | Allowed handoff label |
|---|---|
| Technical passed; visual/commercial not reviewed | `技术通过，待视觉/商业复核` |
| All applicable document checks passed | `客户可交付版` for files only. State the separate rehearsal status. |
| Any failed | `待确认版` or `blocked` with named issue |
