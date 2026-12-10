# Kubernetes Secret Management

Do not commit Kubernetes Secret values, passwords, API keys, or credentials to Git.

The application currently does not require runtime secrets.

If a secret is required in the future, create it locally:

kubectl create secret generic devops-assessment-secrets --from-literal=EXAMPLE_KEY=replace-with-real-value

Never use real credentials in source-controlled YAML files.

For production, use a managed secret solution such as AWS Secrets Manager with an appropriate Kubernetes integration and least-privilege IAM permissions.

Review Git changes before committing to ensure that no secret values are included.
