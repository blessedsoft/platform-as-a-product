# Golden-path demo

This is the repeatable demo script for the prototype.

1. Generate a service:

   ```cmd
   python scripts\create_service.py payments-api --output generated
   ```

   Expected result: `Created generated\\payments-api`.

2. Run its automated checks:

   ```cmd
   python -m unittest discover -s generated\payments-api\tests -v
   ```

   Expected result: four passing tests.

3. Start the service:

   ```cmd
   python generated\payments-api\app.py
   ```

4. In a second terminal, exercise the golden path:

   ```cmd
   curl.exe http://localhost:8000/health
   curl.exe http://localhost:8000/
   curl.exe http://localhost:8000/metrics
   ```

   The first two calls return JSON, and the last returns a Prometheus-compatible
   `http_requests_total` metric. The generated repository also contains a CI workflow,
   Dockerfile, monitoring configuration, service README, and a CI/CD workflow that
   publishes the image to GHCR after a successful push to `main`.

5. Review the captured execution evidence in [`screenshots/`](screenshots/):
   service generation, passing tests, health response, and metrics response.

This flow replaces the manual sequence of creating a repository, wiring a test job,
adding a health endpoint, documenting the service, and configuring metrics.
