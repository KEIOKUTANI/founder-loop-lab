# LP Check Starter

Use [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) to choose a UX requirement. Use Playwright to assert what your landing page actually does when a visitor interacts with it.

## Run the included example

Requires Node.js 20+ and Chromium. Run from this directory:

```sh
npm install
npx playwright install chromium
npm run demo
```

The local demo runs a fictional seedling pickup page. The clean version passes. The faulty version shows B but transfers A, detected at 390px and 1280px. See demo-result.json.

## Apply it to your page

1. With UI UX Pro Max installed, run the local search below. Replace the query with your page's purpose. We used the results for visible labels and feedback after an action.
2. Choose one safe, non-submitting interaction. In `spec.mjs`, map the accessible labels, result selector and two example inputs. Write the expected output independently from your product rules. Use a second input that should produce a different result.
3. Start your staging or local preview server and run the check. It exits 0 for no failures, 1 for mismatches and 2 when the check cannot run.

```sh
python3 /path/to/ui-ux-pro-max/scripts/search.py "mobile form visible labels feedback" --domain ux
npm run check -- http://127.0.0.1:3000/
```

The example adapter targets a native select, a button and a readonly field. For another interaction, adapt the actions in `check.mjs` while retaining the independent expected results. The test checks the visible output, transferred value and horizontal overflow. It blocks cross-origin requests and non-GET/HEAD requests by default. Use a test preview with no real submission actions, and substitute test data for real addresses or other personal data. Use local fixtures for external dependencies.

UI UX Pro Max provides the UX recommendations. The tests encode the expected content for this example, and the upstream tool is not bundled. Broader defect coverage and time savings remain unmeasured.
