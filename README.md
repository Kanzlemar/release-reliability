# Release Reliability

[![CI](https://github.com/ppsudipta/release-reliability/actions/workflows/release-reliability-tests.yml/badge.svg?branch=main)](https://github.com/ppsudipta/release-reliability/actions/workflows/release-reliability-tests.yml) · [Watch the original lab](https://github.com/ppsudipta/release-reliability/releases/download/v0.1.0/walkthrough.mp4) · [Portfolio](https://ppsudipta.github.io/#lab-release-reliability) · [MIT](LICENSE)

**Readiness says 200. Three of the next 20 requests fail. Would your pipeline catch it?**

Run a local HTTP smoke test before promoting a build. Check a read-only endpoint, require a JSON key if needed, and use the exit code to stop the next CI step. Python 3.10+, no runtime dependencies.

## Try it in a minute

```sh
git clone https://github.com/ppsudipta/release-reliability.git
cd release-reliability
python3 release_check.py --interactive
```

Choose **1** for a healthy release or **2** to inject three HTTP 503s. Both use a real server on an ephemeral loopback port. The second example deliberately returns exit code 1.

| Demo | Readiness | Work requests | Decision |
| --- | --- | --- | --- |
| Healthy | HTTP 200 | 20/20 successful | PASS |
| Regression | HTTP 200 | 17/20 successful | BLOCK |

For a non-interactive demo run `python3 release_check.py --demo regression --format text`. If you want a reusable command, install directly from Git with [pipx](https://pipx.pypa.io/).

```sh
pipx install git+https://github.com/ppsudipta/release-reliability.git
```

## Check your own build

Start a disposable HTTP service on 127.0.0.1. Use routes that are safe to call repeatedly. For a products endpoint returning an object such as `{"products":[]}`, run the following from the clone. With pipx, replace `python3 release_check.py` with `release-check`.

```sh
python3 release_check.py --port 8000 --ready /health --work /api/products \
  --require-key products --samples 20 --min-pct 95 --format json
```

1. The readiness route must return exactly 200. Otherwise the check stops before sampling.
2. Send 20 sequential GET requests to the work route. Require HTTP 200. Redirects fail. When a key is requested, HTML login pages and JSON objects missing that key also fail.
3. Compare the exact success count with the threshold. At 95%, 19/20 passes and 18/20 blocks. Display rounding never determines the decision.

| Exit | Meaning |
| --- | --- |
| 0 | Passed |
| 1 | Readiness or request check failed |
| 2 | Invalid command arguments |

Output defaults to text in a terminal and JSON when piped. Use `--format json` or `--format text` to override it. Responses are summarized without recording bodies. Use a separate job deadline in CI.

### GitHub Actions

Run after checking out this repository, setting up Python and starting the test application on the same runner. Replace the paths to match your application.

```yaml
- name: Check the products API
  timeout-minutes: 2
  run: python3 release_check.py --port 8000 --ready /health --work /api/products --require-key products
```

[GitHub workflow](.github/workflows/release-reliability-tests.yml) · [GitLab CI](examples/gitlab-ci.yml) · [Jenkins](examples/Jenkinsfile) · [Kubernetes](examples/README.md)

### Docker

```sh
docker build -t release-check:local .
docker run --rm --network none release-check:local --demo healthy
```

To check another container, share its network namespace with `--network container:my-test-app` instead of `--network none` and supply the app's internal port and routes. Loopback inside an isolated container addresses that container.

## Explore the original rollback lab

```sh
python3 release_lab.py --scenario regression
python3 release_lab.py --scenario healthy
```

The lab measures a known-good baseline, tries the candidate and simulates rollback inside the same process if needed. In the regression, 20/20 baseline requests succeed, 17/20 candidate requests succeed, and 20/20 recovery requests succeed. A bad baseline aborts the experiment. [Measured JSON](https://github.com/ppsudipta/release-reliability/releases/download/v0.1.0/result.json)

**The two commands have different jobs.** The lab returns 0 when the scenario behaves as expected, including an expected rollback. The release checker returns 1 when a candidate fails the gate. Use the checker for CI. Neither command deploys or rolls back infrastructure.

## Limits

- The checker samples between 1 and 100 sequential requests. A small synthetic sample cannot establish long-term availability, latency or capacity. Choose a threshold appropriate for your workload.
- Only local HTTP, with a two-second socket timeout. No authentication, query strings or TLS. JSON validation checks key presence only and reads up to 64 KiB plus one byte to detect oversized bodies.
- The demo simulates faults. Real rollout decisions also need representative traffic, a safe recovery plan and checks for irreversible side effects.

## Contribute

[Run the tests and propose a change](CONTRIBUTING.md) or [report a reproducible problem](https://github.com/ppsudipta/release-reliability/issues/new/choose). If this helps your next rollout review, star the repository to find it again.

To record the original walkthrough, install Playwright and Chromium in a local environment, install ffmpeg and run `python3 record_walkthrough.py`. Recording is optional. The tests and CLI require none of these tools.
