# Codebase Understanding Phase

**When to skip:** If a scout report with the relevant file list already exists, skip this phase.

## Core Activities

### Codebase Search
- Search the files of the codebase yourself for the files needed to complete the task
- Cover each task aspect in turn and note the files it needs
- Finish the search before analysis
- Start from names, imports, and entry points to find relevant code in large codebases

### Project Context Discovery

Do not assume a standard documentation corpus. Discover context by role:

1. Read the repository's loaded instructions and root README.
2. Follow its documentation navigation to locate current development and security rules, architecture or source maps, product requirements, and any design-system guidance relevant to the task.
3. Verify documented structure and behavior against current source, tests, manifests, and build configuration.
4. If navigation is absent, incomplete, or conflicting, search the files to locate the owning evidence and record the actual paths for the plan.

Documentation serves human and AI collaborators; current implementation evidence determines what is actually present.

### Environment Analysis
- Review development environment setup
- Analyze dotenv files and configuration
- Identify required dependencies
- Understand build and deployment processes

### Pattern Recognition
- Study existing patterns in codebase
- Identify conventions and architectural decisions
- Note consistency in implementation approaches
- Understand error handling patterns

### Integration Planning
- Identify how new features integrate with existing architecture
- Map dependencies between components
- Understand data flow and state management
- Consider backward compatibility

## Best Practices

- Start with documentation before diving into code
- Use targeted file searches for discovery
- Document patterns found for consistency
- Note any inconsistencies or technical debt
- Consider impact on existing features
