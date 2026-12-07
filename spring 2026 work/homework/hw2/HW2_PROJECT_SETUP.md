# HW2 — Santorini Maven Project Setup

Purpose: create a clean Java Maven project for HW2/Santorini from the public assignment spec.

Recommended timing: do this when you are ready to start HW2. HW2 is independent of HW1, so there is no need to set it up earlier unless you want the empty scaffold ready.

---

## 0. Prerequisites

Open **Git Bash** or the VS Code terminal.

Check Java:

```bash
java -version
```

Check Maven:

```bash
mvn -v
```

If either command fails, install/configure the JDK and Maven before continuing.

---

## 1. Go to the parent folder where your homework folders live

Example:

```bash
cd ~/cmu-software-construction
```

Use your real parent folder path if different.

---

## 2. Create the HW2 Maven project

Run this from the parent folder:

```bash
mvn -B archetype:generate \
  "-DgroupId=edu.cmu.santorini" \
  "-DartifactId=HW2-Santorini" \
  "-DarchetypeGroupId=org.apache.maven.archetypes" \
  "-DarchetypeArtifactId=maven-archetype-quickstart" \
  "-DarchetypeVersion=1.5"
```

This creates:

```text
HW2-Santorini/
  pom.xml
  src/main/java/edu/cmu/santorini/App.java
  src/test/java/edu/cmu/santorini/AppTest.java
```

---

## 3. Enter the project folder

```bash
cd HW2-Santorini
```

---

## 4. Confirm Maven works

Run:

```bash
mvn test
```

Expected result: Maven compiles the starter project and runs the default test successfully.

---

## 5. Replace the starter class names later

The archetype creates placeholder files:

```text
App.java
AppTest.java
```

When implementing Santorini, replace these with real domain classes such as:

```text
Board.java
Cell.java
Worker.java
Player.java
Move.java
Game.java
```

Do not keep all game logic inside `App.java`.

---

## 6. Suggested package structure

Keep source files under:

```text
src/main/java/edu/cmu/santorini/
```

Keep tests under:

```text
src/test/java/edu/cmu/santorini/
```

Example final structure:

```text
HW2-Santorini/
  pom.xml
  src/
    main/
      java/
        edu/
          cmu/
            santorini/
              Board.java
              Cell.java
              Worker.java
              Player.java
              Game.java
    test/
      java/
        edu/
          cmu/
            santorini/
              BoardTest.java
              GameTest.java
```

---

## 7. Recommended first implementation order

Implement the core model before any UI:

```text
1. Board size and cells
2. Tower heights and domes
3. Player workers
4. Legal movement
5. Legal building
6. Turn sequence
7. Win condition
8. Invalid-move handling
9. Unit tests
10. Optional UI or command-line interface
```

---

## 8. Git setup for this project

If this HW2 folder should be its own Git repository, run inside `HW2-Santorini`:

```bash
git init
git branch -M main
git add -A
git commit -m "Initial HW2 Santorini Maven project"
```

To create a GitHub repo and push it with GitHub CLI:

```bash
gh repo create HW2-Santorini --private --source=. --remote=origin
git push -u origin main
```

Use `--public` instead of `--private` only if the course rules allow public repositories.

---

## 9. Normal workflow after setup

Each work session:

```bash
mvn test
git status
git add -A
git commit -m "Describe the completed change"
git push
```

Commit after each coherent change, not only at the end.
