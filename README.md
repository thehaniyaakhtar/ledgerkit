# ledgerkit

A tiny fixed-income, FX and risk toolkit in pure Python (no dependencies):

- `ledgerkit.daycount`: ACT/360, ACT/365F and 30/360 year fractions
- `ledgerkit.bonds`: accrued interest, dirty price, current yield
- `ledgerkit.fx`: conversion and cross rates via USD quotes
- `ledgerkit.risk`: historical Value-at-Risk, maximum drawdown
- `ledgerkit.returns`: simple and cumulative returns, annualized volatility

```bash
pip install pytest
pytest
```

## Demo repository for FourEyes

This repo is a test subject for [FourEyes](https://github.com/thehaniyaakhtar/FourEyes), an AI debugging
agent. It contains **intentionally planted bugs**:

| Branch | Symptom | Paste into FourEyes |
|---|---|---|
| `main` | bond accrued-interest tests fail | `https://github.com/thehaniyaakhtar/ledgerkit` |
| `bug/fx-cross-rate` | currency conversions are wrong | `https://github.com/thehaniyaakhtar/ledgerkit/tree/bug/fx-cross-rate` |
| `bug/var-off-by-one` | Value-at-Risk is understated | `https://github.com/thehaniyaakhtar/ledgerkit/tree/bug/var-off-by-one` |

The `main` bug is a cross-file one: the failing tests are in `test_bonds.py`, but the cause is elsewhere.

## FourEyes as a GitHub Action

`.github/workflows/foureyes.yml` runs FourEyes from the **Actions** tab on any branch. It downloads
nothing extra, finds the bug, verifies the fix against the full suite, and opens a pull request with the
audit report. It never merges: you review and merge (or close) the pull request.

It needs a `GROQ_API_KEY` repository secret and **Settings → Actions → General → "Allow GitHub Actions to
create and approve pull requests"** switched on.
