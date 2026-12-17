# Stage 4.1 local release review

17 December 2026 · Windows · Python 3.13 · v0.1.0

## Verification record

- Fresh isolated environment with application, test and notebook dependencies. Dependency check passed. All 69 automated tests passed, including the 100 optimisation and 150 pairwise Gini comparisons embedded in the suite. See [baseline verification](verification.md) and [metrics exercises](metrics.md).
- A deep project path exceeded the Windows path limit inside a notebook dependency. Repeating installation with a short temporary environment path succeeded. Follow the root README. Direct dependencies are specified, transitive dependencies are not fully locked.
- The [teaching notebook](../notebooks/allocation.ipynb) ran five code cells in a new kernel. Assertions cover hand awards, alternate Gini calculation, contrasting deprivation effects, the 19% bound and total unmet hours.
- Local Chrome smoke test exercised four tabs, checked the downloaded ZIP for archive integrity and confirmed five strategy and sixty district CSV records for the default case. Automated tests separately compare export contents with the reference reports.
- Visual review at 1520 and 390 CSS pixels found clipped axis labels and a partially hidden tab. Automatic margins, a responsive tab layout and data-scaled trade-off axes were applied. See [overview](../assets/overview.png), [sensitivity](../assets/sensitivity.png) and [narrow display](../assets/narrow.png). The scatter axes adapt to the data, so compare numeric values across scenarios. Points can overlap. Use the table for precise comparisons.
- For optional browser verification install Playwright 1.66.0 in a test environment with Chrome available. Run the dashboard locally, then run `python tools/browser_review.py 8501` with the actual port. This regenerates the three screenshots. The browser test used the local running server, separate from the fresh Python test environment.

## Interpretation and remaining decisions

This was a technical and visual review. No formal accessibility audit, participant usability study, device matrix or empirical validation was performed. The 390-pixel check used desktop Chrome emulation. The proposed study has no participant data.

The author approved Stage 4.1 and public release under the portfolio's [MIT License](../LICENSE). The dashboard runs locally. No hosted service is required to reproduce these results.
