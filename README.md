# Invoice report

A disposable fixture for a rehearsal of i-Hun/kumonren#544. Synthetic data only.

`python -m app orders.csv` prints an HTML table of invoices.
CI installs the pinned dependencies, runs the tests and builds `report.pyz`:
`python report.pyz orders.csv`.
