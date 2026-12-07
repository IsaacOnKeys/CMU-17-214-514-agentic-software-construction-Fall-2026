# Reconstructed AWS deployment baseline

This replaces the inaccessible course baseline. It is an adaptable one-instance scaffold for YOUR HW5 system, not a deployed service or a completed learner pipeline. Preserve your HW2 infra/ directory. No resources are created by reading these files or by package validation.

## 1. Adapt and freeze before provisioning

Carry the same v3 application forward. Add health `x_commit` containing the FULL source commit baked at image build time, not merely a runtime variable anyone can change. For a Node image, accept ARG BUILD_COMMIT in its Dockerfile, write an immutable version file during build, and return it from /api/health. Retain `ok:true`. Test a mismatched runtime variable cannot change the response.

Copy compose.production.yaml, Caddyfile, remote-deploy.sh, send_deploy.py and wait_health.py into deploy/ in the app. Add your actual databases/queues/volumes and restart settings; the generic template intentionally cannot guess the learner's architecture. Do not mount per-replica local files as a shared database. The baseline image serves API AND frontend on port 3001; adapt routing if your frontend is a separate image. Keep volumes across ordinary deploy/restart. Collect versioned DB migration/backup and rollback instructions before deploying.

Use a hostname you control with DNS pointing to the instance. Caddy supplies public TLS and HTTP challenge/redirect on 80/443; no public database, notifier inspection, Docker daemon or SSH port. A DNS change is a separately approved action. Read [Caddy HTTPS prerequisites](https://caddyserver.com/docs/automatic-https). Do not point public traffic at Jenkins from HW4.

## 2. Identity, cost and approved resource inventory

Before any AWS mutation, choose an explicit CLI profile and region and run `aws --profile <profile> --region <region> sts get-caller-identity`. Record a redacted account/role/region; never print credentials. Inspect stack.yaml and obtain a current regional estimate for instance hours, encrypted gp3 storage, public IPv4, outbound traffic, registry and telemetry. Personal AWS has no Academy $50 enforcement: choose a spend limit/duration and budget alerts plus a stop timer; neither is a hard billing cap. Link all created IDs/tags to the workbook's checkpoint/operating teardown rows and progress/cloud-resources.md. Obtain approval for the concrete provisioning plan.

The stack needs an existing VPC with DNS and a PUBLIC subnet with an Internet Gateway route. It deliberately adds no NAT gateway, load balancer or new VPC. Parameters: VpcId, SubnetId, InstanceType (default t3.small), ImageId (regional Amazon Linux 2023 SSM AMI). User data installs Docker and Compose 2.39.2 with checksum verification. Allow time for boot and check cloud-init/SSM health. The root EBS volume is encrypted and deleted on termination; do not terminate before capture.

Approved deployment example (replace identifiers, inspect parameters first):

```sh
aws --profile <profile> --region <region> cloudformation deploy --stack-name <hw06-stack> --template-file deploy/stack.yaml --capabilities CAPABILITY_IAM --parameter-overrides VpcId=<vpc> SubnetId=<public-subnet> --tags Project=cmu-selfstudy-hw06
aws --profile <profile> --region <region> cloudformation describe-stacks --stack-name <hw06-stack>
```

Record every output and retained resource. Configure DNS to PublicIp. Use Session Manager for administration; root user data does not install an application or secrets.

## 3. Secrets and private packages

Create /opt/selfstudy/runtime.env with mode 600 using a protected Session Manager interaction or secure secret manager. Put the keyed NOTIFY_URL and your own service configuration there, never in the deployment bundle, workflow, image, terminal command arguments or logs. Review HTTP-client logging to redact its full URL/path. Use a scoped read-only GHCR credential stored by Docker on the instance (credential helper preferred); no PAT in the image/stack/SSM command. Never capture /root/.docker/config.json or runtime.env. Rotate any leaked real credential and retain proof the old one no longer authenticates.

Create PRIVATE GHCR packages for `<owner>/<repo>-api`, `-traffic`, `-stack`, or verify default private visibility after the first publish before using them. Grant the repository's Actions token write access and the instance read access. ci/private_packages.py fails closed unless all three actual package visibilities are private; a private Git repository alone is insufficient.

## 4. CI identity and pipeline

Use an existing GitHub OIDC provider in your AWS account; do not create a duplicate blindly. Deploy oidc-role.yaml with that provider ARN, exact owner/repository and InstanceId after reviewing its policy. It permits SSM commands only on that instance and the AWS-RunShellScript document, plus invocation status reads. Configure the GitHub `hw06` environment to accept only main. The role trust uses that environment subject; the workflow also restricts deployment to main. Store AWS_REGION, INSTANCE_ID, PUBLIC_HOSTNAME and DEPLOY_ROLE as environment variables, not long-lived AWS access keys.

Copy ci/pipeline.yaml to .github/workflows/pipeline.yaml and ci/ scripts into your app. Adapt checks.sh to YOUR chosen stack with an ADR while retaining tests, justified static gate, critical dependency gate and gitleaks 8.30.1 whole-history scan. Baseline commands use Node/npm. Lock dependencies and make the app Dockerfile honor BUILD_COMMIT at build time. Add the provided load/traffic.mjs and its Dockerfile.

The pipeline publishes app and traffic images and a third private stack image containing compose/Caddy/release metadata (no secrets). It records immutable digests in release.env, deploys that stack through SSM, then waits up to 240s for external TLS health's exact x_commit. A failed gate, private-visibility check, SSM command or health wait fails the job. PRs cannot deploy. Both jobs have timeouts, branch runs cancel superseded runs, dependencies are cached and docs/transcripts-only changes skip. Prove these behaviors from actual run history; the scaffold does not establish a passing deployment.

## 5. Checkpoint, operating block and rollback

Checkpoint: run a real first deploy, capture deployed health, tests/static gate and private stack publication; observability ADR <=300 words. Capture before tearing down idle infrastructure. Recreate only when the operating row is due.

Operating: independently verify every gate, security probe and alert test; keep the external notifier on a separate operator-controlled host. Freeze the traffic hash. Start traffic once, deliberately, with `docker compose --env-file release.env -f compose.production.yaml --profile operating up -d traffic` after service health. It runs a real 12,600s block and is not included in ordinary deploy startup; redeploying api must not restart traffic or reset block timing. A crash or restart needs explicit evidence and may require a new block. Record exact UTC start/end and every commit active during it.

Rollback: preserve prior stack/app/traffic digests, release.env, volume backup and migration compatibility. Reapply the prior nonsecret stack bundle after a reviewed failure; confirm exact-commit health and data compatibility. Never run compose down -v as rollback.

## 6. Capture THEN approved teardown

Run capture-remote.sh through Session Manager; it writes real compose logs, process/version state and a timestamped tar.gz on the instance without copying runtime.env. Start an SSM loopback tunnel in a separate terminal:

```sh
aws --profile <profile> --region <region> ssm start-session --target <instance-id> --document-name AWS-StartPortForwardingSession --parameters '{"portNumber":["8008"],"localPortNumber":["8008"]}'
```

Download the named archive and .sha256 from http://127.0.0.1:8008/ to a PRIVATE local evidence directory and verify SHA256. Stop the transient server with `systemctl stop hw06-evidence` after retrieval. Preserve raw originals privately, review for secrets, record redactions, and commit only safe telemetry. Export CI run history, health evidence, metric/alert history, traffic start/stop and actual capture times separately; compose logs alone do not include external monitoring history. Collect the independent service DB/plan with the assessor only. Confirm all needed evidence opens locally before deleting anything.

Present the exact account/region/stack/resource inventory for teardown approval. Stop traffic and record its actual stop, then delete only the approved CloudFormation stacks (instance and separate OIDC-role stack if created for this unit). An example after approval: `aws --profile <profile> --region <region> cloudformation delete-stack --stack-name <exact-stack>` followed by `cloudformation wait stack-delete-complete`. Verify EC2 terminated, root volume deleted, no retained disks/addresses/log resources left billing, and DNS record removed if authorized. Do not delete a shared VPC, subnet, GitHub OIDC provider or pre-existing registry. Retain or remove private registry artifacts according to the agreed evidence policy. Update the cost ledger and workbook with actual teardown evidence.

The baseline requires native AWS/GitHub validation at the JIT trigger; no cloud acceptance is claimed during authoring. References: [AWS Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html), [GitHub image publishing](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images).
