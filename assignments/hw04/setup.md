# Exact Jenkins setup

The author downloaded a full-history archive to upstream/jenkins. To restore if absent, from course root run `git clone --single-branch --branch jenkins-2.568.1 https://github.com/jenkinsci/jenkins.git assignments/hw04/upstream/jenkins` (no --depth). Verify `git rev-parse jenkins-2.568.1^{commit}` is ce61ddbf36650c15c4567ccd5d5215d43eaea99f and `git rev-parse --is-shallow-repository` is false. Preserve all licenses. This historical version is for the exercise, not a public Jenkins service.

At the HW4 trigger run `python assignments/hw04/tools/prepare.py --output <new-private-working-path>` from the course root. Git identity must be configured for the scaffold commit. It removes the clone's origin before creating hw4-start; add only your intended private remote separately. Never push to upstream. Do not edit the archive.

Use JDK21 (25 allowed) and Maven, preferably WSL on Windows. Verify `java -version` and `mvn -version` select that JDK. From your learner working tree:

```sh
mvn -am -pl war,bom -Pquick-build clean install
mvn -pl core test
mvn -pl test -Dtest=XStream2Security383Test,XStream2AnnotationTest,OldDataMonitorTest test
```

Optional local run (do not expose this old Jenkins publicly):

```sh
MAVEN_OPTS='--add-opens java.base/java.lang=ALL-UNNAMED --add-opens java.base/java.io=ALL-UNNAMED --add-opens java.base/java.util=ALL-UNNAMED' mvn -pl war jetty:run
```

Record baseline output and intentional skips. If setup is still failing after a bounded 30-60 minute investigation, save the exact blocker and recovery task; do not spend a night updating Jenkins or weakening tests. Use the checked-in JUnit5 examples in this snapshot instead of trusting an agent's memory of another version.

Clean evaluation: `python assignments/hw04/tools/evaluate.py --repo <learner-tree> --commit <final-sha> --output <new-evaluation-tree> --run`. Read evaluation.json for copied/ignored paths and commands. An absent --run performs only materialization, not runtime verification. Copy private assessor tests into the clean tree separately before rerunning relevant suites.
