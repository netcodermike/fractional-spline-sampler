# Fractional Spline Sampler

Evaluate a B-spline at fractional parameters using a knot vector and the de Boor algorithm.

![Sample run from Fractional Spline Sampler](docs/demo.webp)

## Interactive explorer

[Open the browser version](https://surfingcoder.com/apps/fractional-spline-sampler/) or open `index.html` directly from a local checkout. The page runs offline without a server. Move the control points and trace a clamped cubic spline with a tangent at the selected parameter.

Use **Download input** to save the current example as JSON for the CLI. Open **Inspect results** for the numerical breakdown. The browser controls cover a bounded example. The command-line interface below supports the full input format.

![Cubic spline and tangent](docs/explorer.webp)

## Run

Install Node.js 22 or newer. Run these commands from the repository root.

```sh
node app.mjs sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Control points are equal-length numeric vectors. The nondecreasing knot vector needs point count plus degree plus one entries. Parameters are unscaled and must lie in the active knot domain. Interior repeated knots use the span to the right, while the final endpoint uses the span to the left.

To sample the whole active domain, replace `parameters` with `sampleCount` from 2 through 10,000. The sampler generates an evenly spaced grid including both endpoints.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and exercises the additional inputs and edge cases.

After building the CLI as described above, run `node --test explorer.test.cjs` with Node.js 22 or newer to check the interactive model, edge case and exported inputs against the original program.
