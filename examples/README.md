# CI and Kubernetes examples

The GitLab and Jenkins jobs run tests and a known-good demo. To gate a build, replace the demo command with a request to a service started on the same runner. A simulated success alone says nothing about your build.

- **GitLab** — Merge the [job](gitlab-ci.yml) into a pipeline with a test stage.
- **Jenkins** — Point a pipeline at [Jenkinsfile](Jenkinsfile) on a Unix agent with Git and Python 3.10+.
- **Docker** — See the [container instructions](../README.md#docker).

## Check a Kubernetes deployment

Use an existing disposable test namespace and explicit context. The wrapper needs kubectl and access to observe the deployment, select its pods and port-forward. It never applies a manifest or changes a deployment.

```sh
python3 examples/check_deployment.py --context kind-demo --namespace demo \
  --deployment shop --container-port 8080 --ready /health --work /api/products \
  --require-key products
```

The script waits for rollout status, opens an ephemeral loopback port to one selected pod, runs the check and closes the tunnel. Diagnostics go to stderr and the check report goes to stdout. Exit 2 also covers setup or timeout failures. Set a job timeout of at least three minutes.

A passing result covers one pod. It does not test the Ingress, load balancer, TLS termination, traffic distribution or every replica. For a busy deployment, coordinate rollouts so a second revision cannot replace the candidate between checks. Use only safe GET routes.

Run `python3 -m unittest discover -s tests -v` from the root to exercise the wrapper with a simulated kubectl command and real local HTTP requests.
