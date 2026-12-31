# Devstack command guide

Use a shortcut followed by your request. Search this page for a command or a symptom.

## Engineering

| Command | Purpose | Example |
|---|---|---|
| `/dev` | Route a development request by deliverable. Match the smallest set of catalog entries and execute in dependency order. | Choose the right skills to fix my game and redesign its menu |
| `/ultrathink` | Evaluate a difficult tradeoff using two plausible designs and a baseline. Vary the least certain cost. | Should I run the assistant on the Mac or the robot? Compare both with my current setup |
| `/reverse` | Map unfamiliar code from entry point through storage. Follow one real request across modules. | Show me what happens when I press Play |
| `/research` | Resolve a technical uncertainty against versioned primary sources. Reproduce a minimal example. | Check if my version supports offline saves |
| `/assumptions` | Extract hidden premises and rank by impact times uncertainty. | What am I assuming about Wi-Fi in this game? |
| `/decision-record` | Capture forces, alternatives, decision and consequences in an ADR. | Record why we chose SQLite and when to reconsider |
| `/estimate` | Break effort into comparable units and model best, typical and blocked paths. | Estimate the work for a two-player mode |
| `/feasibility` | Prototype the riskiest dependency with representative input. | Can this laptop run the game at 60 FPS? |
| `/cost-model` | Price compute, storage and transfer per successful operation. | Estimate monthly hosting costs for 500 players |
| `/dependency-map` | Trace build and runtime imports separately. Collapse cycles into groups. | Show which parts of my app use the score library |
| `/blast-radius` | Follow a proposed change through callers, stored records and public contracts. | What could break if I rename player ID? |
| `/invariants` | Write always-true domain rules as predicates over state transitions. | Write rules that keep coin balances valid |
| `/benchmark-choice` | Compare candidate tools on identical fixtures and resource budgets. | Compare two game engines on the same scene |
| `/buy-build` | Compare integration, ownership, migration and exit costs over one horizon. | Should we build our own chat or use a service? |
| `/failure-analysis` | Rank failure modes by severity and detectability. Assign mitigations. | What happens if saving fails halfway through? |
| `/simplify` | Remove one proposed layer and trace responsibilities left behind. | Do we really need three separate servers? |

## Planning

| Command | Purpose | Example |
|---|---|---|
| `/plan` | Sequence vertical milestones around the first usable result. | Plan a playable first version of my RPG |
| `/spec` | Convert vague language to inputs, outputs and error semantics. | Define exactly how trading should work |
| `/stories` | Split journeys into independent actor actions with outcomes. | Split a quest editor into small useful features |
| `/acceptance` | Write Given When Then cases for normal, empty and rejected paths. | How do we know the checkpoint system works? |
| `/scope` | Draw a boundary around a release and record exclusions. | What can we leave out of version one? |
| `/roadmap` | Order outcomes by evidence and dependency instead of calendar guesses. | Put my learning platform updates in order |
| `/critical-path` | Calculate earliest finish along a dependency graph. | Which delay would push back launch day? |
| `/risk-register` | Attach a warning signal, mitigation and fallback to each risk. | List launch risks and how to spot them |
| `/migration-plan` | Stage compatibility, backfill, cutover and retirement. | Plan a safe switch to the new save format |
| `/rollout-plan` | Define cohorts, observation windows and stop conditions. | Plan a beta for 5% of players |
| `/spike` | Timebox an unknown and design a disposable experiment. | Spend one experiment checking whether voice input is fast enough |
| `/backlog` | Deduplicate issues by affected journey and prioritize blockers. | Sort these 40 bug reports by impact |
| `/release-scope` | Group indispensable fixes by supported release branch. | Which fixes belong in tomorrow’s patch? |
| `/handoff` | Record current state, exact next action and pending decisions. | Prepare a new chat to continue this project |

## Architecture

| Command | Purpose | Example |
|---|---|---|
| `/architect` | Choose module boundaries by change frequency and data ownership. | Design the main parts of a coding academy |
| `/domain-model` | Define entities, values and aggregate consistency boundaries. | Define how players, teams and matches relate |
| `/state-machine` | Enumerate states, events, guards and side effects. | Map the transitions from lobby to game over |
| `/event-driven` | Specify event IDs, schema evolution and replay strategy. | Design events for completing quests and earning XP |
| `/service-split` | Isolate an independently deployable capability behind an interface. | Should matchmaking become a separate service? |
| `/monolith` | Group modules behind public exports and enforce import direction. | Organize one app into independent modules |
| `/multi-tenant` | Propagate authenticated tenant scope into queries, caches and jobs. | Keep each school’s student data separate |
| `/queue-design` | Choose delivery guarantees, visibility timeout and dead-letter policy. | Plan how workers process uploaded videos |
| `/cache-design` | Define key dimensions, lifetime, invalidation and miss coalescing. | Decide when to refresh cached leaderboard scores |
| `/offline-first` | Keep local operations with stable IDs and merge on reconnect. | Let players edit levels without Wi-Fi |
| `/capacity` | Estimate peak concurrency from arrival rate and service time. | How many simultaneous matches can we support? |
| `/resilience` | Allocate deadlines across calls and bound retries with jitter. | Keep the menu usable when the rewards service is down |
| `/consistency` | Classify reads by allowed staleness and select consistency boundaries. | When must a new score show up immediately? |
| `/plugin-design` | Define extension lifecycle, capability scope and compatibility negotiation. | Design an add-on system for my editor |
| `/data-flow` | Map producers, transformations, retention and deletion paths. | Trace where a deleted profile’s information goes |
| `/observability-design` | Link logs, metrics and traces to user-visible failures. | What should we record to explain slow saves? |

## Programming

| Command | Purpose | Example |
|---|---|---|
| `/build` | Turn a project or feature contract into a working vertical slice. Wire real storage, UI and errors as applicable then run the full journey. | Build a working quiz that saves scores |
| `/python` | Model input boundaries with types and use context managers for resources. | Read a CSV and report malformed rows |
| `/typescript` | Narrow unknown inputs and exhaustively handle discriminated unions. | Handle every possible quest status with types |
| `/javascript` | Track promise ownership and event listener disposal. | Stop duplicate clicks after reopening a menu |
| `/rust` | Model ownership across fallible operations and propagate typed errors. | Read a settings file without crashing on a missing key |
| `/go` | Thread context through blocking calls and assign channel closure ownership. | Cancel background workers when a request ends |
| `/cpp` | Encapsulate resource lifetime with RAII and document invalidation. | Fix ownership of a game texture |
| `/c` | Track buffer lengths, allocation ownership and error exits. | Read a fixed-size packet safely |
| `/java` | Separate immutable domain objects from I/O adapters. | Separate player rules from file storage |
| `/csharp` | Propagate cancellation tokens and dispose async resources. | Cancel a pending level download |
| `/swift` | Isolate mutable UI state and cancel obsolete tasks. | Stop background updates when an iPhone screen closes |
| `/kotlin` | Scope coroutines to lifecycle and preserve cancellation. | Cancel an Android screen’s background tasks |
| `/sql` | Define row grain before joining and aggregate at that grain. | Calculate total sales without double-counting items |
| `/shell` | Quote expansions, use temporary directories and propagate failures. | Write a Mac script that handles spaces in filenames |
| `/algorithm` | State the invariant and derive time and space bounds. | Find a faster way to match opponents |
| `/parser` | Define token precedence and source spans before parsing. | Read commands like give player 5 coins |
| `/concurrency` | Define synchronization points and lock order. | Stop two workers from claiming the same task |
| `/streaming` | Process bounded chunks with backpressure and clean cancellation. | Process a huge file a chunk at a time |
| `/serialization` | Specify field defaults and unknown-field handling. | Make old saved games readable after an update |
| `/datetime` | Separate instants from local schedules and specify timezone policy. | Schedule a daily quest across daylight saving changes |

## Design

| Command | Purpose | Example |
|---|---|---|
| `/design` | Compose the main journey around one dominant action and real content. | Design the lesson screen for a coding academy |
| `/design-system` | Extract recurring values into semantic tokens and component variants. | Create shared colors, spacing and button styles |
| `/anti-slop` | Replace decorative cards, empty claims and repeated badges with task-specific content. | Remove generic AI-looking cards from my homepage |
| `/visual-audit` | Annotate screenshot issues by position, severity and likely cause. | Mark what looks wrong in this screenshot |
| `/pixel-perfect` | Align reference and implementation at matching viewport and scale. | Compare my page against my supplied mockup |
| `/motion` | Assign transitions to state changes and support reduced motion. | Make the inventory drawer slide smoothly |
| `/typography` | Define a type scale using real headings, numerals and body copy. | Make long lesson titles easier to read |
| `/palette` | Map semantic colors across surfaces and interaction states. | Pick readable colors for success and failure |
| `/responsive` | Find content breakpoints by resizing until layout fails. | Fix the sidebar covering the play button on phones |
| `/dashboard` | Arrange metrics by decision and show units, period and freshness. | Show XP, streak and recent activity clearly |
| `/components` | Specify anatomy, variants, keyboard behavior and composition. | Build a reusable button with loading and error states |
| `/microinteractions` | Give immediate feedback while reconciling delayed success or failure. | Show immediate feedback when a player saves |
| `/accessibility` | Trace reading order, accessible names and keyboard navigation. | Make the quiz usable with a keyboard |
| `/ux-review` | Walk a target persona through a goal and count decisions and reversals. | Find where a beginner gets stuck signing up |
| `/brand` | Derive a distinctive visual motif and voice from audience needs. | Give my coding app a consistent personality |
| `/icons` | Normalize optical size, baseline and stroke on a shared grid. | Make these toolbar icons look equally sized |
| `/layout` | Align content to a grid with explicit spacing relationships. | Align the editor and instructions side by side |
| `/dark-mode` | Remap surface elevation, borders and status colors for dark backgrounds. | Fix unreadable graphs in dark mode |
| `/onboarding` | Shorten the path to first success and defer optional configuration. | Get new players into their first match faster |
| `/design-qa` | Compare implemented states with approved screens and prioritize deviations. | Check every screen against my approved design |

## Frontend

| Command | Purpose | Example |
|---|---|---|
| `/react` | Derive render state from props and isolate external effects. | Stop a React component subscribing twice |
| `/vue` | Separate computed derivations from watchers and scope effects. | Fix a Vue total that doesn’t update |
| `/svelte` | Locate reactive dependencies and bind updates to component lifetime. | Clean up timers when a Svelte panel closes |
| `/nextjs` | Separate server data access from interactive client components. | Keep private settings out of my Next.js browser code |
| `/css` | Identify the containing block and winning cascade rule. | Find which CSS rule is stretching the page |
| `/forms` | Model touched, submitted and server error states. | Keep my draft when submission fails |
| `/routing` | Encode shareable state in canonical URLs. | Make Back return to the previous lesson |
| `/frontend-state` | Assign local, URL and remote state one owner each. | Keep my profile picture consistent across screens |
| `/fetch` | Cancel obsolete requests and guard against stale responses. | Stop an old search replacing newer results |
| `/hydration` | Compare server HTML with first client render and defer browser-only values. | Fix the page changing on first load |
| `/i18n` | Externalize messages with plural and interpolation rules. | Add Chinese and English lesson labels |
| `/pwa` | Scope service worker caches by build and define update behavior. | Make downloaded lessons open offline |
| `/charts` | Choose encodings by comparison task and provide a data alternative. | Show missing practice days correctly on a graph |
| `/tables` | Coordinate sorting, selection and pagination by stable identity. | Keep the right player selected after sorting |
| `/websocket` | Reconnect with bounded backoff and resume from last sequence. | Recover live match updates after reconnecting |
| `/frontend-build` | Inspect emitted assets and configure public base paths. | Fix blank pages when hosted under a subfolder |

## Backend

| Command | Purpose | Example |
|---|---|---|
| `/api` | Define public resources, validation and error envelopes. | Define requests and errors for saving a score |
| `/rest` | Map HTTP methods to resource semantics and conditional updates. | Stop one edit overwriting a newer edit |
| `/graphql` | Bound resolver fan-out and batch related reads per request. | Reduce repeated queries for a list of teams |
| `/grpc` | Evolve message fields without reusing removed field numbers. | Keep old app clients working after a message update |
| `/webhooks` | Verify provider signatures with the official library before processing. | Handle repeated payment notifications safely |
| `/pagination` | Use a stable composite cursor with a unique tiebreaker. | Stop results appearing on two pages |
| `/idempotency` | Bind operation keys to caller and request fingerprint atomically. | Make retries award XP only once |
| `/jobs` | Persist checkpoints and separate retryable from permanent failures. | Resume a failed batch of video conversions |
| `/scheduler` | Define timezone, overlap and missed-run policies. | Schedule the weekly reset without running it twice |
| `/rate-limit` | Choose quota scope, burst size and retry guidance. | Limit how often one player can send requests |
| `/file-upload` | Bound stream size, validate content and isolate stored objects. | Reject oversized uploads and clean up partial files |
| `/notifications` | Separate delivery channels, preferences and deduplication. | Respect notification choices when sending reminders |
| `/search` | Normalize queries and rank exact matches against partial matches. | Put exact course titles above partial matches |
| `/api-version` | Maintain contract fixtures across supported versions. | Support both old and new app responses |
| `/middleware` | Order request IDs, authentication, validation and exception mapping. | Put sign-in checks and error logging in the right order |
| `/server-shutdown` | Stop admission, drain accepted work and bound final cleanup. | Finish active saves before stopping the server |

## Databases

| Command | Purpose | Example |
|---|---|---|
| `/schema` | Model keys, nullability and referential actions from domain rules. | Design tables for players, quests and rewards |
| `/indexes` | Match index prefix to equality, range and ordering needs. | Speed up finding a player’s recent matches |
| `/query-plan` | Find the earliest large estimate error and inspect statistics. | Explain why this database query scans so many rows |
| `/transactions` | Choose isolation from a concrete forbidden anomaly. | Prevent two players buying the last item |
| `/db-migrate` | Expand schema, populate in batches and switch readers before contraction. | Change the database while older clients still run |
| `/backfill` | Use a stable watermark and checkpoint only committed batches. | Fill missing XP totals without restarting from zero |
| `/backup` | Restore a snapshot into an isolated instance. | Prove we can restore yesterday’s backup |
| `/dedupe` | Define canonical winners and remap dependent keys in a preview. | Merge duplicate profiles while preserving scores |
| `/partition` | Choose partition boundaries from access patterns and retention. | Split match history by month |
| `/connection-pool` | Budget connections across replicas and bound checkout wait. | Stop servers running out of database connections |
| `/orm` | Detect lazy reads inside loops and prefetch required relationships. | Find why listing 30 players causes 31 queries |
| `/data-quality` | Profile nulls, uniqueness, freshness and cross-field rules. | Find impossible dates and duplicate player IDs |

## Mobile

| Command | Purpose | Example |
|---|---|---|
| `/ios` | Connect navigation and view state to scene lifecycle. | Restore the correct iPhone screen after reopening |
| `/android` | Persist lightweight state across activity recreation. | Keep my Android draft when rotating the phone |
| `/flutter` | Isolate rebuilds and dispose controllers with their owning widget. | Stop a Flutter widget updating after it closes |
| `/react-native` | Separate native dependencies from JS state and check platform branches. | Check why this React Native feature only works on Android |
| `/mobile-storage` | Version local data and migrate on first open. | Upgrade saved phone data without losing notes |
| `/push` | Handle notification routing from cold, background and active states. | Open the correct lesson from a notification |
| `/permissions` | Ask at point of use and provide a denial fallback. | Keep practice mode usable if camera access is denied |
| `/deep-link` | Validate incoming route parameters and defer protected destinations until sign-in. | Open a shared quest link after sign-in |
| `/mobile-sync` | Queue pending operations locally and expose conflicts. | Merge offline edits when the phone reconnects |
| `/battery` | Measure idle wakeups and batch nonurgent background work. | Find why the app drains battery overnight |
| `/mobile-layout` | Account for safe areas, keyboard and dynamic text. | Keep Submit visible above the phone keyboard |
| `/mobile-release` | Check bundle identity, build number and signing configuration privately. | Check that the new mobile build upgrades cleanly |

## Games

| Command | Purpose | Example |
|---|---|---|
| `/game-design` | Define player fantasy, verbs, constraints and a first playable slice. | Design a two-minute arena game with a clear win condition |
| `/gameplay` | Implement input, rule resolution and feedback as separate stages. | Implement collecting a key and opening a door |
| `/game-feel` | Tune input buffering, acceleration and feedback one variable at a time. | Make jumping respond faster to a button press |
| `/game-loop` | Connect action, consequence, reward and next decision. | Give players a new decision after each round |
| `/combat` | Separate startup, active and recovery windows from animation rendering. | Make each sword swing hit only once per enemy |
| `/level-design` | Introduce a mechanic safely, vary it and combine it with a prior challenge. | Design a level that teaches wall jumps gradually |
| `/world-building` | Connect factions, resource constraints and locations through player choices. | Connect three rival towns through a shared resource |
| `/game-ai` | Define perception, pursuit, lost-target and return states. | Make guards stop chasing when they lose sight of me |
| `/game-economy` | Ledger currency sources and sinks by session length. | Check whether players earn coins too quickly |
| `/progression` | Map XP thresholds to unlocks and persisted claims. | Prevent duplicate level-up rewards |
| `/multiplayer` | Assign authoritative state and reconcile prediction with snapshots. | Fix players jumping around after reconnecting |
| `/game-ui` | Prioritize combat cues and map controls across input devices. | Make the inventory block attacks while open |
| `/game-physics` | Separate fixed physics steps from visual interpolation. | Stop fast objects passing through walls |
| `/game-animation` | Align transitions to movement speed and gameplay events. | Cancel a dodge without leaving the character stuck |
| `/unity` | Inspect editor version, assemblies and scene references before modifying prefabs. | Check Unity scenes for missing prefab references |
| `/roblox` | Split Luau client presentation from server-owned rewards. | Make Roblox rewards consistent for two players |
| `/scratch` | Model broadcasts, sprites and clone lifecycle. Check project asset references. | Check whether my Scratch game actually has playable scripts |
| `/webgame` | Scale canvas for pixel density and map pointer to logical coordinates. | Fix canvas clicks after resizing the browser |
| `/playtest` | Give players an unprompted goal and log stalls, deaths and retries. | Find where new players abandon the tutorial |
| `/balance` | Compare strategies under matched starting states and varied skill. | Check whether one strategy wins too often |

## AI

| Command | Purpose | Example |
|---|---|---|
| `/ai-architect` | Separate deterministic rules from model decisions and validate outputs. | Decide which parts of the assistant should use AI |
| `/local-llm` | Budget weights, context cache and runtime overhead against free memory. | Test whether a small model fits on my device |
| `/model-selector` | Compare candidates on identical labeled tasks and total serving cost. | Compare models for planning short robot tasks |
| `/agent-builder` | Define state, available tools, budgets and terminal conditions. | Build an assistant that knows when to stop retrying |
| `/multi-agent` | Compare a routed specialist model against a single model on the same cases. | Compare several AI specialists against one assistant |
| `/prompt-engineer` | Separate instructions, examples and variable input then ablate each change. | Improve my prompt using questions it hasn’t seen |
| `/rag` | Chunk by semantic boundaries and retain source offsets. | Answer questions from my SDK docs with sources |
| `/embeddings` | Record model version, dimensions and normalization policy. | Find related lessons by meaning instead of exact words |
| `/ai-memory` | Scope stored facts by user, provenance and expiry. | Let a user correct a remembered preference |
| `/tool-calling` | Validate arguments against schema and gate effects on authorization. | Check AI-generated arguments before calling a tool |
| `/mcp-builder` | Define tool schemas, capability negotiation and structured errors. | Expose my lesson search as an MCP tool |
| `/vision` | Normalize image orientation and map detections back to source coordinates. | Map detected hands back onto the original image |
| `/speech` | Segment audio and separate partial transcripts from committed commands. | Prevent a partial voice command from firing twice |
| `/ai-evaluation` | Label expected outcomes and define scoring before sampling. | Grade my assistant against known answers |
| `/inference-optimize` | Profile prefill and decode separately before changing batching or precision. | Make local AI answer faster without losing accuracy |
| `/context-manager` | Reserve output space and prioritize active constraints over old logs. | Keep key decisions when a chat gets long |
| `/ai-workflow` | Persist typed stage outputs and retry only failed stages. | Resume an interrupted AI task from its last successful step |
| `/ai-debug` | Freeze inputs and substitute known-good retrieval, prompt and tool outputs individually. | Find whether a wrong answer came from search or the model |

## Robotics

| Command | Purpose | Example |
|---|---|---|
| `/robot-architect` | Separate sensing, planning and actuation with timestamped contracts. | Design how the assistant connects its camera, planner and lights |
| `/vbot` | Check EDU version, service status, bound interface and endpoint from the actual client. | Explain why VBot says ready but localhost refuses connections |
| `/vbot-addon` | Compare manifest, runtime target, handler registration and package root with a working example. | Check my VBot add-on manifest and packaged files |
| `/robot-vision` | Calibrate camera coordinates and reject old frames. | Stop tracking a person after they leave the camera |
| `/pose-detection` | Compare anatomical right wrist and shoulder in documented axes over consecutive confident frames. | Tell a right-hand raise from a mirrored left hand |
| `/robot-voice` | Separate wake, transcript, intent and acknowledgment with a correlation ID. | Prevent the assistant from reacting to its own speech |
| `/sensor-fusion` | Align timestamps and coordinate frames before weighting measurements. | Combine sensor readings taken at different times |
| `/robot-behaviour` | Define guards, timeout, cancellation and cleanup per behavior. | Cancel a waiting robot task before it triggers |
| `/edge-ai` | Profile preprocessing, inference and postprocessing on target resources. | Measure which part of on-device vision is slow |
| `/robot-simulator` | Replay timestamped fixtures through fake device adapters. | Test a missing robot acknowledgment without hardware |
| `/robot-diagnostics` | Build a timeline from device heartbeat, network, service and application logs. | Find where the dashboard loses contact with VBot |
| `/robot-safety` | Model watchdog, emergency stop and explicit rearm in simulation. | Simulate lost control signals and safe recovery |

## Debugging

| Command | Purpose | Example |
|---|---|---|
| `/debug` | Rank competing causes and run the cheapest discriminating experiment. | Work out why the game crashes after a round |
| `/root-cause` | Walk backward from the symptom to the earliest invalid state. | Trace a negative score back to the first wrong update |
| `/reproduce` | Reduce inputs and environment while preserving the failure signature. | Reduce this crash to a few repeatable steps |
| `/trace` | Propagate a correlation ID across asynchronous boundaries. | Follow a save through the browser, server and database |
| `/bisect` | Use known good and bad revisions in an isolated worktree with a deterministic predicate. | Find the first code change that broke loading |
| `/log-analysis` | Normalize timestamps and group repeated messages by signature. | Separate the first error from repeated retry messages |
| `/crash-analysis` | Match symbols to the crashing build and isolate the first relevant frame. | Explain this crash report using the matching build |
| `/memory-leak` | Compare retained objects after repeated identical operations and cleanup. | Find why RAM rises each time I open the editor |
| `/race-condition` | Force candidate interleavings with barriers instead of sleeps. | Reproduce two threads overwriting one another |
| `/network-debug` | Trace the configured endpoint through resolution, connection, TLS and application response. | Find why the device connection times out |
| `/api-debug` | Compare a redacted failing request to the documented contract field by field. | Compare this failing request with a working one |
| `/build-debug` | Find the first actionable compiler or linker failure and isolate the target. | Find the first real error in this long build log |
| `/dependency-debug` | Compare resolved versions and peer constraints against the lockfile. | Resolve incompatible package versions |
| `/environment-debug` | Diff runtime versions, variable presence and paths without values. | Find why this runs on one Mac but fails on another |
| `/regression` | Compare old and new behavior on the same fixture and isolate changed assumptions. | Find what changed since the last working release |
| `/verify-fix` | Recheck the reported fix independently using original steps and a nearby variant. | Confirm the latest patch really fixes the reported bug |

## Testing

| Command | Purpose | Example |
|---|---|---|
| `/test` | Map acceptance criteria to the cheapest reliable test layer. | Choose the right tests for a new trading feature |
| `/unit-test` | Isolate deterministic logic and table-drive boundary inputs. | Check XP at 99, 100 and 101 points |
| `/integration-test` | Exercise real adapters against disposable dependencies. | Test the score service with a disposable database |
| `/e2e` | Drive a user journey using visible roles and stable data. | Sign in, finish a lesson and verify progress after reload |
| `/contract-test` | Share consumer expectations with provider fixtures. | Check whether the new server still supports my old app |
| `/property-test` | Generate valid inputs from invariants and shrink failures. | Try many generated inventories and check totals stay correct |
| `/snapshot-test` | Normalize volatile values and review focused output diffs. | Compare saved UI output while ignoring timestamps |
| `/visual-test` | Freeze fonts, viewport and animations before image comparison. | Catch unexpected layout shifts using screenshots |
| `/load-test` | Model realistic arrival patterns on an authorized isolated target with stop limits. | Measure how a test server handles rising traffic |
| `/flake` | Diagnose shared state, clock and ordering through shuffled repeats. | Find why the same test randomly passes or fails |
| `/coverage` | Map uncovered branches to user risk and add meaningful assertions. | Identify important behavior my tests never check |
| `/fixtures` | Build minimal named data factories with explicit overrides. | Build reusable sample players for tests |
| `/mock-test` | Fake external boundaries and compare fake outputs to a real contract. | Make a fake payment service behave like the real contract |
| `/smoke-test` | Select fast read-only checks across essential services. | Check whether the app starts and can read a lesson |
| `/compatibility-test` | Choose oldest, newest and highest-use supported environments. | Run the same feature on supported browser versions |
| `/acceptance-test` | Translate a requirement into a black-box demonstration. | Prove a new player can finish the first quest |

## Security

| Command | Purpose | Example |
|---|---|---|
| `/secure-defaults` | Review initial service exposure and default permissions. | Check what a new installation exposes by default |
| `/authorization` | Centralize ownership and role checks on the server. | Make sure players can only edit their own profiles |
| `/authentication` | Integrate a supported identity provider and validate sessions via its SDK. | Verify that expired sessions require sign-in |
| `/secrets` | Move credentials to the approved secret store and redact diagnostics. | Keep private keys out of logs and source files |
| `/privacy` | Map personal fields to purpose, retention and deletion handlers. | Trace which personal information the app keeps |
| `/input-validation` | Parse data at trust boundaries with typed limits. | Reject invalid usernames before saving them |
| `/dependency-health` | Inventory locked packages and compare vendor advisories and supported fixes. | Check whether our dependency versions need security updates |
| `/headers` | Configure browser protections around required resource origins. | Set browser protections without breaking required assets |
| `/audit-log` | Record actor, operation, object and outcome with minimal fields. | Record who changed a team setting without saving private data |
| `/session-policy` | Set expiry, revocation and secure cookie settings through framework controls. | Check whether signing out really ends the session |
| `/least-privilege` | Map each runtime identity to required operations and narrow grants. | Give a reporting worker read-only access |
| `/secure-storage` | Use platform secure storage and documented lifecycle APIs. | Store sign-in tokens using the phone’s secure storage |

## Performance

| Command | Purpose | Example |
|---|---|---|
| `/profile` | Attribute wall time to CPU, waiting and I/O using a representative trace. | Find where this slow app spends its time |
| `/cpu` | Reduce repeated work inside the hottest sampled stack. | Reduce repeated calculations in the game loop |
| `/memory` | Measure allocation rate and peak live data separately. | Lower the memory needed to load large images |
| `/startup` | Move nonessential initialization beyond first usable interaction. | Measure time from launch to the first usable button |
| `/bundle` | Attribute compressed bytes to imports and split infrequent routes. | Reduce the JavaScript downloaded on first visit |
| `/render` | Identify expensive layout, paint or redundant updates in a frame trace. | Find why scrolling drops frames |
| `/latency` | Break a slow request into critical-path spans. | Explain why some saves take four seconds |
| `/throughput` | Vary bounded worker counts until saturation. | Find how many jobs the server can finish per minute |
| `/io` | Batch small reads or writes within durability constraints. | Reduce tiny file writes without losing saved progress |
| `/cache-tuning` | Measure hit ratio, eviction churn and stale reads by key class. | Check why the cache keeps throwing away useful items |
| `/gpu` | Separate CPU submission from GPU frame cost and examine overdraw. | Find what makes this 3D scene slow to draw |
| `/perf-budget` | Set a regression threshold from baseline noise and user goals. | Fail a build when the homepage gets noticeably slower |

## DevOps

| Command | Purpose | Example |
|---|---|---|
| `/ship` | Match artifact version to tested revision and verify release prerequisites. | Check whether this exact build is ready to release |
| `/ci` | Order quick checks before costly jobs and isolate caches by lockfile. | Run automated tests whenever code changes |
| `/cd` | Promote one immutable artifact between environments. | Promote the tested build from staging to production when authorized |
| `/docker` | Separate build and runtime stages and minimize runtime permissions. | Package my server in a small container |
| `/kubernetes` | Align readiness, startup and liveness probes with service behavior. | Stop a slow-starting service from restarting repeatedly |
| `/infrastructure` | Review declarative resource changes against current state. | Preview which cloud resources a settings change would replace |
| `/monitoring` | Map user journeys to success and latency indicators. | Show when players cannot finish matches |
| `/alerts` | Define actionable thresholds and deduplicate related symptoms. | Warn the operator when saves keep failing |
| `/incident` | Establish impact timeline, containment options and recovery signals. | Organize the response to an outage |
| `/rollback` | Check compatibility of prior binaries with current schema and config. | Check whether we can return to the previous release |
| `/config` | Define typed settings with precedence and startup validation. | Catch a missing setting before the server starts |
| `/feature-flags` | Define default behavior, targeting, owner and expiry. | Turn a new feature on for selected testers |
| `/runbook` | Turn a known failure into diagnostic branches and reversible actions. | Write a checklist for recovering a failed worker |
| `/disaster-recovery` | Order restoration by dependencies and define data and time objectives. | Rehearse restoring the whole service after data loss |

## Git

| Command | Purpose | Example |
|---|---|---|
| `/review` | Review the diff against its base. Trace changed contracts to callers and report concrete regressions with file locations. | Review my changes for bugs before I merge |
| `/commit` | Group coherent hunks and explain behavior and motivation. | Group only the login fix into a commit |
| `/pull-request` | Draft a reviewer guide covering rationale, risk and test evidence. | Write a clear pull request with test evidence |
| `/merge-conflict` | Reconstruct both sides from the common ancestor and preserve intentions. | Resolve two edits while keeping both intended behaviors |
| `/branch-plan` | Order dependent branches and choose merge targets. | Split a large update into reviewable branches |
| `/changelog` | Group user-visible changes since the last release by impact. | List user-visible changes since the last version |
| `/git-history` | Trace a behavior across renames and inspect surrounding changes. | Find who changed this function and why |
| `/worktree` | Isolate a task in a unique worktree from the intended base. | Try a fix separately without disturbing unfinished edits |
| `/issue-triage` | Normalize issue reports and merge duplicates by underlying symptom. | Group duplicate bug reports and prioritize blockers |
| `/release-tag` | Compare intended version with existing tags and release artifacts. | Check that the release tag points to the tested code |

## Documentation

| Command | Purpose | Example |
|---|---|---|
| `/readme` | Lead with purpose, prerequisites and shortest successful run. | Write setup instructions for someone new to my project |
| `/tutorial` | Teach one concept per runnable increment. | Teach Python loops using a working score counter |
| `/api-docs` | Describe authentication, parameters, responses and error semantics. | Document the leaderboard API with example responses |
| `/architecture-doc` | Trace one request through components and ownership boundaries. | Explain how a lesson travels from database to browser |
| `/migration-guide` | Pair old and new usage with compatibility notes. | Show developers how to move from version one to two |
| `/troubleshooting` | Organize symptoms by cheap discriminating checks. | Write a guide for diagnosing a blank screen |
| `/code-explain` | Walk a concrete input through changing values and control flow. | Walk through this function with an example input |
| `/doc-review` | Compare instructions with current code and flag broken references. | Check whether the setup instructions still work |
| `/release-notes` | Translate changes into user actions and upgrade warnings. | Explain the update to players in plain language |
| `/glossary` | Extract overloaded terms and define them with contrasting examples. | Explain terms like client, server and session |

## Product

| Command | Purpose | Example |
|---|---|---|
| `/polish` | Walk the main flow and repair the highest-impact visual and interaction defects first. | Make the lesson editor easier to use and check the result |
| `/upgrade` | Inspect current journeys and prioritize a coherent new capability over scattered additions. | Plan and build a meaningful update while preserving progress |
| `/discovery` | Turn complaints into testable customer problems. | Find the problem behind requests for more hints |
| `/prioritize` | Rank features by reach, evidence, impact and effort ranges. | Rank five proposed features by impact and effort |
| `/analytics` | Define event names, trigger timing and minimal properties. | Count each completed lesson only once |
| `/funnel` | Establish eligible cohort and ordered conversion steps. | Find where learners drop out between signup and lesson one |
| `/experiment` | Define assignment unit, primary metric and stopping rule before launch. | Design a fair test of two tutorial styles |
| `/retention` | Compare cohorts by first meaningful action and return window. | Measure how many new players return a week later |
| `/feedback` | Group feedback by job and severity while retaining counterexamples. | Group complaints without counting one player ten times |
| `/usability` | Write neutral tasks and record success, hesitation and recovery. | Write a test that lets beginners try the app without coaching |
| `/activation` | Identify the first value-producing event and reduce prerequisites. | Help new users reach their first successful code run |
| `/product-audit` | Inventory shipped promises against working user journeys. | Compare the features we promise with what actually works |

## Refactoring

| Command | Purpose | Example |
|---|---|---|
| `/fix` | Reproduce the defect, patch the first violated contract and rerun adjacent cases. | Fix and retest the bug that resets my score |
| `/extract-function` | Isolate a cohesive calculation and pass dependencies explicitly. | Move the repeated XP calculation into one function |
| `/split-module` | Group code by independent reasons to change and migrate imports. | Break this huge game file into smaller modules |
| `/rename` | Use symbol-aware rename and inspect serialized or dynamic references. | Rename a field while keeping old saves readable |
| `/dead-code` | Check entry points, reflection and build variants before removing unreachable paths. | Check whether this unused-looking function can be removed |
| `/deduplicate` | Compare similar blocks for semantic differences before extracting shared policy. | Combine two similar reward rules safely |
| `/dependency-inversion` | Move infrastructure behind a consumer-owned interface. | Let tests use a fake database without changing game rules |
| `/legacy-api` | Add compatibility adapters and migrate consumers incrementally. | Replace an old API without breaking existing callers |
| `/type-hardening` | Replace nullable flag combinations with explicit domain variants. | Make impossible game states harder to create |
| `/untangle` | Break cyclic dependencies by moving the shared contract inward. | Break the circular dependency between inventory and trading |
| `/modernize` | Upgrade one deprecated interface at a time against installed versions. | Replace a deprecated library call without changing behavior |
| `/error-handling` | Preserve original causes and translate failures at public boundaries. | Show helpful errors while preserving the original cause |

## Tooling

| Command | Purpose | Example |
|---|---|---|
| `/cli` | Specify arguments, exit codes and separate machine output from diagnostics. | Build a command-line tool that exports match scores |
| `/scaffold` | Generate a minimal project from validated parameters. | Generate a starter project without overwriting my edits |
| `/automation` | Make repeated tasks resumable with explicit checkpoints. | Make an interrupted batch job safe to rerun |
| `/extension` | Bind editor commands to activation events and dispose resources. | Add a command to my editor and clean it up on reload |
| `/lint-rule` | Match syntax nodes and exclude documented safe patterns. | Flag a coding mistake automatically in the editor |
| `/formatter` | Preserve syntax while normalizing layout. | Format code without changing what it does |
| `/codemod` | Transform syntax trees and report ambiguous cases without edits. | Update hundreds of old function calls safely |
| `/package` | Define public exports, included files and runtime dependencies. | Verify the packaged library works in a new project |
| `/devcontainer` | Pin toolchain and isolate machine-specific configuration. | Give developers the same isolated setup |
| `/task-runner` | Declare inputs, outputs and dependencies for each task. | Rerun only build steps affected by my changes |

## Orchestration

| Command | Purpose | Example |
|---|---|---|
| `/delegate` | Draft bounded assignments with inputs, exclusions and return format. | Write a precise assignment for a second developer |
| `/parallel-plan` | Compute independent work from dependency and file overlap. | Decide which tasks can run together without file conflicts |
| `/agent-review` | Separate implementer claims from independent verification. | Check another agent’s claimed fix independently |
| `/agent-merge` | Reconcile proposed patches in dependency order and retest interfaces. | Combine two agents’ patches and test them together |
| `/context-brief` | Reduce a task to constraints, evidence and relevant paths. | Summarize just what another developer needs to start |
| `/role-design` | Assign decision rights and escalation boundaries by specialty. | Decide who designs, implements and verifies a feature |
| `/consensus` | Compare proposals against common criteria and run a tie-breaking test. | Resolve disagreement between two proposed designs |
| `/agent-budget` | Allocate limited runs by expected information gain. | Set limits on repeated AI attempts |
| `/agent-recovery` | Recover incomplete work from artifacts and checkpoints. | Resume work after an agent stops halfway |
| `/agent-contract` | Define typed handoff fields and validation requirements. | Define what one agent must return to the next |
| `/work-queue` | Order ready tasks by prerequisites and assign unique ownership. | Assign ready tasks without giving two workers the same job |
| `/agent-audit` | Match reported changes to actual diffs and test output. | Compare an agent’s completion report with the actual changes |

## Modes

| Command | Purpose | Example |
|---|---|---|
| `/autopilot` | Break open-ended work into reversible increments and verify after each. | Complete the authorized upgrade and check every requested item |
| `/architect-mode` | Explore two designs and record the decision before coding. | Compare two architectures before writing code |
| `/senior-mode` | Review implementation for maintainability, contracts and operational support. | Review this design for long-term maintenance problems |
| `/startup-mode` | Build the shortest usable journey from entry to value. | Build the smallest usable version of my idea |
| `/production-mode` | Harden failure recovery, observability and deployment readiness. | Prepare the app for real failures and recovery |
| `/teacher-mode` | Demonstrate one concept then invite a prediction and give targeted feedback. | Teach me this code and quiz me as we go |
| `/swarm-mode` | Partition work by ownership and synchronize at defined integration points. | Coordinate several authorized specialists on independent parts |
| `/rescue-mode` | Snapshot current failures and restore a minimal working baseline first. | Get my broken project running before adding features |
| `/perfection-mode` | Rank remaining defects by user impact and iterate on measurable gains. | Keep improving the editor until these specific tests pass |
| `/speed-mode` | Target the smallest useful change and run focused checks. | Make the smallest useful fix and run focused checks |
| `/research-mode` | Form a testable question and compare authoritative sources with experiments. | Investigate conflicting SDK documentation and test the claim |
| `/maintenance-mode` | Inventory recurring failures and address the highest-cost repeat issue. | Find and prevent the most expensive recurring bug |
| `/challenge-mode` | Construct the strongest counterexample to a proposed solution. | Try to disprove my design with a realistic counterexample |
| `/release-mode` | Coordinate versioning, documentation, checks and gated rollout. | Coordinate the version, tests, release notes and recovery plan |
