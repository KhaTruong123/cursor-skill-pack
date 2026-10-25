# Research & Analysis Phase

**When to skip:** If research reports already exist for this task, skip this phase.

## Core Activities

### Research Each Approach in Turn
- Investigate the different approaches yourself, one at a time
- Finish and note the findings for each before moving to the next
- Each pass covers a specific aspect or approach

### Sequential Thinking
- Use the `ak-fable-thinking` skill for dynamic and reflective problem-solving
- Structured thinking process for complex analysis
- Enables multi-step reasoning with revision capability

### Documentation Research
- Use a documentation lookup skill, if one is installed, or web search / fetch the docs page, if the IDE allows it
- Research plugins, packages, and frameworks
- Find latest technical documentation using llms.txt standard

### GitHub Analysis
- If the `gh` CLI is installed, use it to read and analyze:
  - GitHub Actions logs
  - Pull requests
  - Issues and discussions
- Extract relevant technical context from GitHub resources

### Remote Repository Analysis
When given GitHub repository URL and `repomix` is installed, generate fresh codebase summary:
```bash
# usage: 
repomix --remote <github-repo-url>
# example: 
repomix --remote https://github.com/mrgoonie/human-mcp
```

### Root Cause Analysis
- Do the root cause analysis yourself before planning a fix
- Use when investigating complex issues or bugs
- Prove the cause from evidence before proposing changes

## Best Practices

- Research breadth before depth
- Document findings for synthesis phase
- Identify multiple approaches for comparison
- Consider edge cases during research
- Note security implications early
