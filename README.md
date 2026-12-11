
## Remaining assessment work

- Final project evidence collection and documentation review.
- Terraform AWS apply/runtime verification.
- Kubernetes cluster deployment and runtime validation.

## Implementation status

### Completed
- Terraform configuration authored, formatted, validated, and successfully planned; committed to GitHub.
- AWS EC2 provisioning and API deployment.
- Docker image build and container deployment.
- API health, `/docs`, and `/metrics` endpoint testing.
- GitHub Actions CI/CD workflow successfully executed.
- Kubernetes ConfigMap, Deployment, Service, and HPA manifests created.
- YAML syntax validation completed.
- Prometheus and Grafana observability stack implemented and tested locally using Docker Compose.
- Prometheus metrics scraping and Grafana dashboard panels configured and tested.
- Linux system health automation script successfully tested on EC2 in text and JSON modes.

### Not yet implemented or verified

- Full observability stack.
- Linux health automation runtime testing.


## Project Architecture

```mermaid
flowchart TB
    DEV[Developer] --> GH[GitHub Repository]
    GH --> CI[GitHub Actions CI Pipeline]
    CI --> TEST[Lint, Unit Tests and Security Scan]
    TEST --> IMG[Docker Image]

    IMG --> EC2[Amazon EC2]
    EC2 --> API[FastAPI Application]

    subgraph Local Observability
        API --> PROM[Prometheus]
        PROM --> GRAF[Grafana Dashboard]
    end

    TF[Terraform Configuration] --> PLAN[Terraform Plan]
    PLAN -. Planned resources .-> AWS[AWS Infrastructure]

    K8S[Kubernetes Manifests] --> KDEP[Deployment, Service and HPA]
```

**Architecture note:** The FastAPI application is deployed on AWS EC2. Prometheus and Grafana were tested locally using Docker Compose. Terraform configuration was validated and planned but not applied to create additional infrastructure.

## AWS Infrastructure Cost Estimation

| Resource | Configuration | Estimated Cost |
|---|---|---|
| EC2 | t3.micro, Linux | Depends on region and runtime |
| EBS | 8 GB gp3 | Depends on storage usage |
| Data Transfer | Public internet traffic | Depends on traffic |
| IAM | Role and instance profile | No additional service charge |

### Cost Considerations

- AWS costs depend on region, runtime hours, storage, and data transfer.
- AWS Academy Learner Lab may have usage restrictions and temporary credits.
- The current EC2 instance is used for assessment and testing.
- Terraform configuration was planned but not applied to create additional infrastructure.
- Stop or terminate unused resources to avoid unnecessary charges.
- Use the AWS Pricing Calculator for accurate estimates.

Pricing reference: https://calculator.aws/




## AI assistance

AI assistance was used for scaffolding and explanations. All commands, configurations, and deployment behavior are tested and reviewed by the candidate before submission.
