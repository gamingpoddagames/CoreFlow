# CoreFlow V1
Independent GitHub health scanner and rule-based installable web assistant. No ChatGPT or OpenAI API.

## Setup
1. Create a fine-grained GitHub token for the intended repositories with Actions read access (write only for optional retries) and Metadata read access. Set an expiration.
2. Save it as the repository Actions secret COREFLOW_TOKEN. Never paste it into the web app or commit it.
3. Run CoreFlow health from Actions. Download health-report artifact. Hourly schedule runs at minute 17 UTC, subject to GitHub scheduling and quotas.
4. Optional: set repository Actions variable COREFLOW_RETRY to true. This retries only first-attempt recent infrastructure setup failures before user steps have executed, for the explicit active allowlist. Publishing errors and unknown outcomes require investigation; no blind resubmission.
5. Enable GitHub Pages from main / root in Settings > Pages. Open the resulting HTTPS URL in Chrome or Edge and use Install app/Add to Home screen if available.

## Commands
- help
- check all (public repository links)
- status REPO (public recent runs)
- fix REPO (guidance only)

The browser never receives the secret. Private repositories are scanned by the scheduled authenticated job. The UI is rule-based, not an LLM. Arbitrary code repair, authenticated manual chat actions, publication receipt verification and native APK/EXE are not implemented. GitHub Actions is not a persistent AI server. Review quotas and token expiry. No production publisher has been modified by this project.
