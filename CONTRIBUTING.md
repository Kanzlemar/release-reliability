# Contributing

The goal is a small, predictable smoke test that runs locally with Python 3.10+ and no required cloud accounts or third-party runtime packages.

1. Check open issues and pull requests. For a large change, discuss the use case before coding.
2. Fork the repository and create a short branch based on main.
3. Reproduce the issue with a local fixture, make a focused change, and add a regression test.
4. Run the checks below. Explain the behaviour before and after, the commands run and any checks you could not run.

```sh
python3 -m unittest discover -s tests -v
python3 release_lab.py --scenario regression
python3 release_lab.py --scenario healthy
python3 release_check.py --demo healthy --format json
```

Also run `python3 release_check.py --demo regression --format json` separately. Expect exit 1 and three HTTP 503s. The Kubernetes wrapper tests use a fake kubectl on POSIX platforms. No cluster is needed.

Use synthetic data and loopback servers. Never include credentials, real customer data, internal hostnames or production logs. Keep the lab's expected-rollback exit behaviour separate from the CI gate. Document CLI changes in the README.

A useful first contribution is a focused test for an uncovered HTTP edge case. Check the [issue list](https://github.com/ppsudipta/release-reliability/issues) for suggestions.
