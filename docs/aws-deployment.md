# AWS deployment — engineering prototype

[← Back to project](../README.md)

## Deployment architecture

```mermaid
flowchart TB
 Dev["Developer workstation<br/>Docker build"] -->|"Image push"| ECR["Amazon ECR<br/>four image repositories"]
 Users["Browser / HTTP client"] --> ALB["Application Load Balancer<br/>path-based listener rules"]
 subgraph VPC["AWS VPC · eu-central-1"]
 ALB --> ECS["Amazon ECS / Fargate<br/>task-manager-app"]
 ECS -->|"read/write"| RDS[("Amazon RDS<br/>PostgreSQL")]
 ECS -->|"logs"| CW["Amazon CloudWatch Logs"]
 end
 ECR -.->|"container images"| ECS
 classDef cloud fill:#eef4fb,stroke:#3979ad,color:#1d3448;
 class ALB,ECS,ECR,RDS,CW cloud;
```

## Implemented during development

- **Amazon ECR:** repositories for the Auth, Task, Notification and Frontend images.
- **Amazon ECS Fargate:** cluster `task-manager-cluster`, task definition `task-manager-app`; images executed as separate containers.
- **Amazon RDS:** PostgreSQL database for application persistence.
- **Application Load Balancer:** HTTP routing to backend/frontend target groups; `/auth/*`, `/tasks*`, `/notifications*` and `/` routes were configured during the prototype.
- **Amazon CloudWatch:** service/container logging.
- **Region:** `eu-central-1` (Frankfurt).

This describes the deployment work performed during the project. It is **not a claim that the AWS infrastructure is currently online**. Components were stopped or removed to control costs; snapshots were created during teardown.

## What the public repo does and does not automate

The repository's GitHub Actions workflow runs tests **locally on a GitHub-hosted CI machine** using Docker Compose. It does **not** deploy automatically to AWS, and does not require AWS credentials. ECS/RDS resources and routing were provisioned manually during earlier deployment work.

## Reproduction considerations

To reproduce the public cloud deployment, configure AWS IAM roles, VPC/security groups, ECR image push, RDS connectivity, ECS task definitions, target groups, ALB listener rules and CloudWatch log groups. Avoid hardcoded credentials; use appropriate managed secret storage and restrict database exposure. Monitor AWS costs carefully: ECS Fargate, RDS and ALB can incur charges even when the project is not actively used.

## Limitations

The prototype does not establish a production-ready public HTTPS application. The local Docker Compose setup remains the recommended reproducible evaluation environment.
