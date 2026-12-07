# Lab 13: Design Pattern Review Template

Source: CMU 17-214/514 Spring 2026 Lab 13

Use this file as `work/labs/lab13/pattern-template.md`.

## Completion checklist

- [ ] Proxy template completed
- [ ] Proxy follow-up questions answered
- [ ] Composite template completed
- [ ] Composite follow-up questions answered
- [ ] Decorator template completed
- [ ] Decorator follow-up questions answered

---

# Proxy Pattern

## 1. Description

Define the key characteristics of the Proxy pattern.

- What object does the proxy stand in for?
- What interface, if any, do the proxy and real object share?
- What behavior does the proxy add before, after, or instead of forwarding calls?
- How is Proxy different from Decorator and Adapter?

**Answer:**


## 2. Pros

Explain why this pattern is useful.

- What problem does it solve?
- What design principles does it support?
- How can it improve modularity, safety, performance, or access control?

**Answer:**


## 3. Cons

Explain why this pattern can be harmful or overused.

- What complexity does it introduce?
- Can it hide expensive operations or side effects?
- Can it make control flow harder to understand?
- What testing/debugging problems can it create?

**Answer:**


## 4. UML Diagram

Draw a UML object model for the pattern.

Suggested structure:

```text
Client --> Subject
Subject <|.. RealSubject
Subject <|.. Proxy
Proxy --> RealSubject
```

Replace this with your own UML diagram:

```text

```

## 5. Example

Describe a past programming experience where Proxy would have improved your solution.

If you cannot think of one, describe a scenario where Proxy would have made the solution worse.

**Answer:**


## 6. Self-review / TA-style follow-up questions

Answer these after filling the template.

- Why is this a Proxy and not a Decorator?
- What invariant or contract must the proxy preserve?
- Could the client tell whether it is using the proxy or the real object?
- What would go wrong if the proxy cached stale data?
- Where would you put tests for the proxy-specific behavior?

**Answers:**


---

# Composite Pattern

## 1. Description

Define the key characteristics of the Composite pattern.

- What is the common component interface?
- What is the leaf object?
- What is the composite object?
- How does the composite recursively contain components?
- How is Composite different from ordinary containment?

**Answer:**


## 2. Pros

Explain why this pattern is useful.

- What problem does it solve?
- What design principles does it support?
- How does it simplify client code?
- How does it support recursive structures?

**Answer:**


## 3. Cons

Explain why this pattern can be harmful or overused.

- Can it make the interface too broad?
- Can it blur the difference between leaves and composites?
- Can it make validation or invariants harder?
- What happens if some operations only make sense for composites?

**Answer:**


## 4. UML Diagram

Draw a UML object model for the pattern.

Suggested structure:

```text
Client --> Component
Component <|.. Leaf
Component <|.. Composite
Composite --> Component : children
```

Replace this with your own UML diagram:

```text

```

## 5. Example

Describe a past programming experience where Composite would have improved your solution.

If you cannot think of one, describe a scenario where Composite would have made the solution worse.

**Answer:**


## 6. Self-review / TA-style follow-up questions

Answer these after filling the template.

- Why is this a Composite and not just a list of objects?
- What operation can be applied uniformly to leaves and composites?
- What recursive invariant must the structure preserve?
- How would you prevent cycles if the structure should be a tree?
- How would you test nested composites?

**Answers:**


---

# Decorator Pattern

## 1. Description

Define the key characteristics of the Decorator pattern.

- What common interface do the base object and decorator share?
- What object does the decorator wrap?
- What behavior does the decorator add?
- Can decorators be stacked?
- How is Decorator different from Proxy and subclassing?

**Answer:**


## 2. Pros

Explain why this pattern is useful.

- What problem does it solve?
- What design principles does it support?
- How does it avoid subclass explosion?
- How does it support runtime composition?

**Answer:**


## 3. Cons

Explain why this pattern can be harmful or overused.

- Can it create many small wrapper objects?
- Can it obscure the actual behavior of an object?
- Can decorator order matter?
- What testing/debugging problems can it introduce?

**Answer:**


## 4. UML Diagram

Draw a UML object model for the pattern.

Suggested structure:

```text
Client --> Component
Component <|.. ConcreteComponent
Component <|.. Decorator
Decorator --> Component : wrapped
Decorator <|-- ConcreteDecoratorA
Decorator <|-- ConcreteDecoratorB
```

Replace this with your own UML diagram:

```text

```

## 5. Example

Describe a past programming experience where Decorator would have improved your solution.

If you cannot think of one, describe a scenario where Decorator would have made the solution worse.

**Answer:**


## 6. Self-review / TA-style follow-up questions

Answer these after filling the template.

- Why is this a Decorator and not a Proxy?
- What behavior is preserved from the wrapped object?
- Does decorator order matter in your example?
- Could subclassing solve the same problem? Why is Decorator better or worse?
- How would you test stacked decorators?

**Answers:**


---

# Final Comparison

## Proxy vs Composite vs Decorator

| Question | Proxy | Composite | Decorator |
|---|---|---|---|
| Main purpose |  |  |  |
| Core structure |  |  |  |
| Relationship to wrapped/contained object |  |  |  |
| Typical use case |  |  |  |
| Main risk |  |  |  |
| How client sees it |  |  |  |

## Short distinction summary

Write 2–4 sentences distinguishing the three patterns.

**Answer:**


