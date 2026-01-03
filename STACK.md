# STACK.md (Template)

<!-- format: stack-v0.1.0 -->

Purpose: a single source of truth for "how we build and run software here".

## Agentic framework
- Version: 0.2.3
- Profile: core+product
- Installed: 2026-01-03
- Source: https://github.com/tomgun/agentic-framework

## Summary
- What are we building: A CLI tool for fetching and displaying weather information (current, next day, and 5-day forecast) for any city with colored terminal output and ASCII graphics.
- Primary platform: CLI (command-line interface)

## Languages & runtimes
- Language(s): Python
- Runtime(s): Python 3.12
- Specific versions: Python 3.12.1+

## Frameworks & libraries
- CLI framework: Click 8.1+
- Terminal UI: rich 13.7+
- HTTP client: requests 2.31+
- Config/validation: pydantic 2.5+
- Testing: pytest 7.4+, pytest-mock 3.12+
- API mocking: responses 0.24+

## Documentation verification (recommended)
<!-- Ensures agents use current, version-correct documentation -->
<!-- See: .agentic/workflows/documentation_verification.md -->
<!-- - doc_verification: context7  # context7 | manual | none -->
<!-- - context7_enabled: yes -->
<!-- - context7_config: .context7.yml -->
<!-- - strict_version_matching: yes -->

## Documentation sources (for manual verification)
<!-- If not using Context7, agents must check these sources match STACK versions -->
<!-- Example: -->
<!-- - Next.js: https://nextjs.org/docs (version selector: v15.1) -->
<!-- - React: https://react.dev (v19) -->

## Toolinguv (modern Python package/project manager)
- Formatting/linting: ruff (format + lint)

## Testing (required)
- Unit test framework: pytest with pytest-mock
- Integration/E2E (optional): pytest with responses library for API mocking
- Test commands:
  - Unit: `uv run pytest tests/unit/`
  - Integration: `uv run pytest tests/integration/`
  - E2E: N/A
  - All: `uv run pytest`
  - Coverage: `uv run pytest --cov=src --cov-report=term-missing N/A -->`
  - E2E: `<!-- fill or N/A -->`

## Development approach (optional)
<!-- Choose development workflow mode -->
<!-- TDD mode (RECOMMENDED): Tests written FIRST (red-green-refactor) -->
<!--   - Better token economics (smaller increments, less rework) -->
<!--   - Forces unit testability by design -->
<!--   - See .agentic/workflows/tdd_mode.md -->
<!-- Standard mode: Tests requ100% TDD as specified by userr implementation -->
<!--   - Use for exploration, prototyping, unclear requirements -->
- development_mode: tdd  <!-- RECOMMENDED for most projects -->
<!-- - development_mode: standard -->

## Sequential agent pipeline (optional but RECOMMENDED)
<!-- Enables specialized agents to work sequentially on features for optimal context efficiency -->
<!-- See: .agentic/workflows/sequential_agent_specialization.md -->
<!-- See: .agentic/workflows/automatic_sequential_pipeline.md -->
- pipeline_enabled: no  <!-- yes | no (default: no) - Start with 'no', enable after reviewing workflow -->
- pipeline_mode: manual  <!-- manual | auto (default: manual) -->
  <!-- manual: Human explicitly invokes each agent ("Research Agent: investigate X") -->
  <!-- auto: Agents hand off automatically after completing their work -->
- pipeline_agents: standard  <!-- minimal | standard | full -->
  <!-- minimal: Planning → Implementation → Review → Git (skip research, tests, docs) -->
  <!-- standard: Research → Planning → Test → Impl → Review → Spec Update → Docs → Git -->
  <!-- full: + Debugging, Refactoring, Security, Performance agents as needed -->
- pipeline_handoff_approval: yes  <!-- yes | no (require human approval between agents) -->
  <!-- yes: Agent asks "Ready for [Next Agent]? (yes/no)" -->
  <!-- no: Agent automatically hands off (still requires approval for commits) -->
- pipeline_coordination_file: ..agentic/pipeline  <!-- Directory for pipeline state files -->

## Git workflow (required)
<!-- How agents interact with Git. See .agentic/workflows/git_workflow.md -->
- git_workflow: direct  <!-- direct | pull_request -->

<!-- Direct mode: Commit directly to branch (solo developer, simple projects) -->
<!--   - Agent commits after human approval -->
<!--   - No PR creation -->
<!--   - Fast iteration -->

<!-- Pull Request mode: Create PRs for review (teams, collaborative projects) -->
<!--   - Agent creates feature branches -->
<!--   - Agent creates PRs after human approval -->
<!--   - Human or CI reviews before merge -->
<!-- PR settings (if git_workflow: pull_request): -->
<!-- - pr_draft_by_default: true  # Create draft PRs until complete -->
<!-- - pr_auto_request_review: true  # Auto-assign reviewers -->
<!-- - pr_require_ci_pass: true  # Wait for CI before suggesting merge -->
<!-- - pr_reviewers: ["github_username"]  # Reviewers to auto-assign -->

## Multi-agent coordination (optional)
<!-- Multiple AI agents working simultaneously. See .agentic/workflows/multi_agent_coordination.md -->
<!-- - multi_agent_enabled: no  # yes | no -->
<!-- - multi_agent_orchestrator: cursor-main  # ID of orchestrator agent (optional) -->
<!-- - multi_agent_workers: -->
<!--     - id: cursor-agent-1 -->
<!--       worktree: /path/to/worktree-1 -->
<!--     - id: cursor-agent-2 -->
<!--       worktree: /path/to/worktree-2 -->
<!-- When enabled, agents use Git worktrees and coordinate via AGENTS_ACTIVE.md -->
Local cache (SQLite or JSON file for caching API responses)
- Messaging/queues (if any): N/A
- External integrations:
  - OpenWeatherMap API (free tier) for weather data

## Deployment
- Target environment: Local CLI installation
- CI: GitHub Actions (pytest, ruff, coverage)
- Release strategy: PyPI distribution with semantic versioning

## Constraints & non-negotiables
- Security/compliance: API key storage in config file or env var, never in code
- Performance: Cache API responses for 5 minutes to reduce API calls
- Reliability: Graceful error handling for network failures and API rate limits
- UX: Colored terminal output with ASCII graphics, Celsius only
- Testing: 100% TDD approach, all features test-first, etc -->
- Performance: <!-- latency, throughput -->
- Reliability: <!-- SLOs if known -->

## Retrospectives (optional)
<!-- Agent-led periodic project health checks. See .agentic/workflows/retrospective.md -->
<!-- Uncomment to enable: -->
<!-- - retrospective_enabled: yes -->
<!-- - retrospective_trigger: both  # time | features | both -->
<!-- - retrospective_interval_days: 14 -->
<!-- - retrospective_interval_features: 10 -->
<!-- - retrospective_depth: full  # full (with research) | quick (no research) -->

## Research mode (optional)
<!-- Deep investigation into specific topics. See .agentic/workflows/research_mode.md -->
<!-- Uncomment to enable proactive research suggestions: -->
<!-- - research_enabled: yes -->
<!-- - research_cadence: 90  # days between field update research -->
<!-- - research_depth: standard  # quick (30min) | standard (60min) | deep (90min) -->
<!-- - research_budget: 60  # default minutes per research session -->

## Quality validation (recommended)
<!-- Automated, stack-specific quality gates. See .agentic/workflows/continuous_quality_validation.md -->
<!-- Agents create this during init based on tech stack -->
- quality_checks: enabled
- profile: python_cli_tool
- pre_commit_hook: optional (user can set up manually)
- run_command: bash quality_checks.sh --pre-commit
- full_suite_command: bash quality_checks.sh --full

## Quality thresholds (stack-specific, optional)
- min_test_coverage: 90
- max_line_length: 100
- linting: ruff (enabled)
- formatting: ruff (enabled)
- security_scan: bandit (recommended)
<!-- - max_memory_mb: 150 -->
<!-- - max_battery_per_hour_percent: 5 -->
<!-- - max_fps_drops: 5 -->


