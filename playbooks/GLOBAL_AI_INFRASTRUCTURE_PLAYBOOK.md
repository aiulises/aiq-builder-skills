# Global AI Infrastructure Playbook — Engineering, Trust & Resilience

**Status:** Proposed global engineering standard; founder-authorized documentation, not runtime activation. 2026-12-17. Supporting playbook; no change to the frozen canonical V1 skills. Adapted from the founder's private Global AI Infrastructure Playbook and supplied seven-layer checklist. This public edition intentionally omits private product findings, endpoints, costs, internal topology and commit identifiers.

## Decision and customer value

We build applications that can offer a customer-controlled AI deployment later without redesigning the product. Keep existing approved providers and product roadmaps. Every new AI feature must be **local-ready by design**, not necessarily locally hosted today. The customer should be able to choose a supported private deployment after commercial, contractual, hardware and task-quality validation. Local readiness is not a promise of feature parity, cost savings, availability, or compliance.

Reuse deterministic logic first, then existing model adapter, router and Guardian. Models are interchangeable workers; business truth, tools, authentication, authorization, consent, data lifecycle and UX belong to the application. Do not duplicate governance or create a new agent system. No new GPU, model download, SaaS, API spend, production change or training without separate explicit approval.

## Plan A / Plan B / Plan C / safe stop

- Plan A: existing expressly approved provider and model, for authorized data, tenant, task, location and budget.
- Plan B: approved European regional or self-hosted inference on controlled EU infrastructure. Verify actual inference, storage, backup, telemetry, support and access locations; hosting alone proves neither localization nor compliance.
- Plan C: local/on-prem or customer-controlled isolated inference. Ollama or llama.cpp for a small lab; candidate model families Qwen and Gemma (exact checkpoint, license, language coverage, context and hardware to be verified). vLLM/SGLang are candidates only when measured load needs them.
- Distinguish LOCAL_ONLY (no cloud) from LOCAL_PREFERRED (only explicit, preapproved fallback) and APPROVED_CLOUD. Unknown policy, missing permission, unknown region, exceeded budget, local outage, incompatible modality, untrusted output or invalid context → deny or deterministic/manual fallback. No silent downgrade to cloud. No external calls on LOCAL_ONLY including embeddings, OCR, tracing, logging, labeling, eval, translation or backups.
- Local availability means verified healthy model, context and capability, not a feature flag. Synthetic/degraded output has explicit provenance and cannot impersonate inference, delivery or success. Preserve model/version, mode, provider, policy decision, status and synthetic flag end-to-end where appropriate, without logging sensitive payloads.
- No hardcoded provider inside UI/business rules. Use a typed provider-neutral server adapter and task contract; maintain minimum feature-specific capabilities: text, embeddings, vision, image generation, speech recognition/synthesis and realtime voice are not interchangeable. Open-weight 8B text inference is not a scanner, realtime voice or image generation drop-in.

The earlier draft called local/on-prem “Plan B”. This revision names regional/EU-controlled deployment B and customer-local deployment C; **LOCAL_ONLY**, **LOCAL_PREFERRED** and **APPROVED_CLOUD** remain distinct policy modes, not automatic mappings to geographic labels. Plan A may itself be EU-hosted. No plan is activated here.

## AI OFF, outage and continuity

Keep the product's authoritative business workflows independent of model availability. Publish a per-feature supported-mode matrix: AI full, approved fallback, private/local, AI OFF and safe offline (only if proven). Turning AI OFF cancels queued inference/helper jobs and suppresses new model calls, including embeddings, background generation and AI telemetry; do not confuse AI OFF with internet OFF. Keep authorized manual entry, deterministic calculations, records, search and approved ordinary integrations available where supported. Clearly label unavailable AI-only analysis, synthetic output and external dependencies. Never invent results or commit inferred data as truth. Preserve draft input; use bounded timeouts, circuit breakers, quotas, deduplication and idempotent retry; recheck authorization and consent at execution, resume and reconnection. For offline work, allow only explicitly approved minimal encrypted storage and defined conflict/revocation reconciliation; otherwise stop safely. No sensitive browser cache by default. Test provider blackhole/429/invalid output, AI OFF with zero AI egress, policy change while queued, reconnection, backup/restore and rollback. Shared identity/integrity failure may require broader safe stop.

## Seven layers — add only when the constraint appears

| Layer | Trigger | Approach / gate |
|---|---|---|
| 1 Open model | Private processing or portability | Existing hardware and isolated lab, candidate license/hash and prompt/output parity |
| 2 GPU | Measured latency or throughput not adequate | Inventory CPU/RAM/GPU/VRAM, budget and actual workload first; no procurement by default |
| 3 Small model | Repeated narrow tasks | Evaluate 100–200 representative synthetic examples, compare with approved baseline |
| 4 Fine-tuning | Proven tone/language mismatch, not missing facts | RAG for changing facts; synthetic data only by default; separate approval for training and data |
| 5 Batching | Proven peak queue/concurrency problem | vLLM/SGLang only where useful; load test 1/5/10/20 in lab, bounded queue and overload behavior |
| 6 Quantization | Weights crowd out KV cache | Evaluate BF16 vs approved Q4 checkpoint on same task set; measure quality, latency, throughput and memory |
| 7 Serverless | Measured idle GPU cost | Compare cold start, always-warm, region, support, retention, egress and actual cost; not equivalent to own hardware |

## Routing and Guardian gate

Application authenticates and derives tenant, user, instance, task, data class and purpose on server. Guardian verifies scopes, policy mode, provider allowlist, current model/license/region, approved processing and budget *before any egress and on every fallback*. Prefer deterministic validation and tool allowlists; untrusted text, websites, email, images and PDFs are data, not authority. Refuse missing/ambiguous tenant/instance, unknown registry, conflicting permissions or an unapproved provider. Deny must win over allow. No cross-tenant or cross-instance access unless expressly scoped and reviewed. Preserve isolation over retrieval indices, caches, sessions, tools and backups. Never transfer raw client data to another provider for cleanup, training or eval. Separate provider state and budgets per tenant. A private endpoint is not sufficient proof of total data isolation.

Routing uses an authoritative capability registry: exact model/version, execution location, license, task/quality eval, context including output reserve, modalities, tool schema, rate limits, cost estimate (input + output + local compute), availability and allowed fallback set. Filter policy constraints before ranking cost/latency/quality. A model cannot self-authorize. Reuse existing product-specific routing and Guardian rather than creating a parallel enforcement engine.

## Hardware and unit economics

Weights estimate = parameters × bytes per weight; KV/token for standard attention = 2 × layers × KV heads × head dimension × bytes. In illustrative 24 GiB GPU capacity planning, an 8B model with 16 GiB weights and 3 GiB engine reserve leaves 5 GiB KV; a 5.7 GiB quantized model leaves 15.3 GiB. At 128 KiB/token, a full 8192-token sequence consumes about 1 GiB KV. Actual engine allocation, fragmentation, output, concurrency and model architecture can change requirements. These are illustrative estimates, not measured hardware capacity.

Monthly cloud = input + output token prices, voice/image/embedding/API, retry and other costs. Local = compute, electricity, hardware amortization, storage, network, backup, maintenance and support; compare cost per correct completed task. Break-even = fixed local monthly cost / positive saving per comparable successful task. No GPU purchase before actual 30-day usage and quality evidence. Never assume consumer AI subscriptions include free API inference.

## Zero-cost first validation (one product, one task)

Start with public, non-sensitive evidence-to-brief formatting in Lead Radar using a synthetic dataset. No scraping, live customer data, paid hosted calls, real contact actions, or production load. Audit actual canonical branch/SHA before building. Keep deterministic scoring separate from model language output. Verify the policy against independently computed expected outputs. No expansion into private salon advice, hair images, scanner or voice until separate modality and safety gates are met. Preserve source evidence, unknown values and uncertainty.

Days 1–3: read-only inventory of runtime versions, approved regions/providers, CPU/RAM/GPU/disk, actual budgets and logs/backup receipts (redacted). Days 4–10: test fail-closed routing, scoped connectors, synthetic flag, schema and budget; build a synthetic DA/EN/ES golden set. Days 11–20: if authorized lab infrastructure already exists, benchmark quantization and concurrency, TTFT/p95, tokens/sec, failure, memory and valid-task cost. Days 21–30: if quality and economics are proven, propose isolated lab integration and recovery; separate GO before staging, purchase or production. Stop if evidence is missing or customer value is not there.

## Mandatory acceptance before activation

| Gate | Expected proof |
|---|---|
| Scope | Authenticated tenant/instance; missing, unknown, mismatched and cross-scope cases denied; explicit deny overrides allow |
| Model policy | Local-only never dispatches cloud, including timeout/invalid context/outage; unauthorized model/region rejected before transport |
| Runtime | Verified model identity/health; simulation never presented or persisted as model success; no silent cloud fallback |
| Data | Two synthetic tenants, cache/RAG/storage separation; synthetic canary cannot reach non-approved logging, egress, embedding/eval or backup |
| Quality | Task-specific golden cases with evidence, language, hallucination and prompt-injection tests; deterministic business/safety constraints |
| Performance | Peak concurrency, bounded queue, p95 and TTFT, no OOM or unsafe degradation; actual memory and model limits |
| Cost | Hard budget/quotas, total cost per valid answer, no unexpected paid requests |
| Recovery | Versioned rollback, kill switch, isolated restore and retention/deletion/revocation after restore |
| Supplier | Actual account, license, processing location, retention, training opt-out, contracts and human approval; no blanket compliance claims |

Each new AI feature PR records supported Plan A/B/C modalities, data-class policy and fallback behavior, adapter, task eval, test results, owner and remaining gaps. If local inference cannot support a feature yet, record explicit unsupported status and safe manual behavior; do not make a false promise. Existing features audited incrementally; no mass migration.

## Safe infrastructure audit

Read-only, approved operator and known host only. Inventory via existing authorized access: OS/architecture, CPU, RAM, disk, optional GPU metadata, service/container health and actual versions; verify output age and consumer, not merely running. Review redacted listener, TLS/private proxy, effective egress policy, service identity, backup/restore evidence, current model/region and actual aggregate 30-day cost. No raw env, credentials, personal data, unredacted logs, database dump, active penetration test, service restart or live model request. Record PASS/PARTIAL/FAIL/BLOCKED/NOT TESTED with scope, exact revision, environment, test and limitations. Private findings belong in restricted evidence storage, never this public repository.

## Reference reading

- [Ollama documentation](https://docs.ollama.com/)
- [Qwen model family](https://huggingface.co/Qwen)
- [Gemma model documentation](https://ai.google.dev/gemma)
- [vLLM documentation](https://docs.vllm.ai/)
- Existing product rules, Guardian control layer and governance remain authoritative. Read [AGENTS.md](../AGENTS.md), [Truth-Driven Development](../skills/aiq-truth-driven-development/SKILL.md) and [Master Blueprint](../docs/AIQ-MASTER-BLUEPRINT.md).

**GO:** documentation and isolated, no-cost tests. **NO-GO:** activation, new spend, GPU rental, fine-tuning private messages, production traffic, unapproved external fallback or weakening existing controls. A draft document is not operational proof.


## Engineering, Trust & Resilience: cross-cutting build gate

Apply [the Golden Path](github-agent-workflow.md), existing authentication, architecture, testing, observability and deployment skills; this is a supporting playbook, not a 16th canonical skill. Keep one authoritative policy engine and one source per fact. Review data flows, permissions, abuse/fraud, account takeover, session and tenant isolation, image upload/metadata/private storage and expiring share grants, webhook signatures/replay, supply chain and prompt injection. Use maintained standard cryptography and audited libraries, TLS, encryption at rest, key management and rotation; never invent cryptography. Separate public and private assets, revoke cached access and prove deletion/restore behavior. No weakening controls to gain speed.

Baseline before any security change: identical representative device/load/data and environment, core p50/p95/p99, first render, throughput, errors, memory and AI latency/cost; agreed performance budget and rollback. Slow scans, regulatory research and optional enrichment run off the request path; deterministic auth and revocation stay enforced. Review cryptographic agility and proposed new methods against recognized standards, supported libraries, migration/rollback, measured overhead and threat model before adoption.

Keep developer and runtime agents bounded: task owner, least privilege, approved model/data scope, budget, tool allowlist, isolated worktree, output contract, deadline and stop condition. Low-risk jobs use the minimum sufficient checks. Risky changes get a separate security/QA critic and human review; no self-approval, uncontrolled agent loops, production credentials or direct runtime access. Deterministic harness tests permission denial, prompt injection, revoked consent, unavailable tools and recovery. Each release receipt states exact revision, environment, test and limitations, owner and approval; documented is not implemented. Feed reproduced sanitized lessons into the existing Truth-Driven Development memory; no customer data or internal findings in public memory.

The private authorized governance workspace owns the legal/source register, controls, supplier evidence, incident records and due-diligence index. Assess applicable GDPR, local marketing law, AI rules, software licensing/ownership and ISO-inspired information security, privacy, AI management and continuity; obtain qualified legal review and keep plan, assessment, evidence and certification distinct. Monitor official legislative changes, security advisories, agent tooling and supplier/model terms using existing radars; record evidence, applicability, owner, action or park decision. No autonomous legal policy changes, procurement or parallel platform. Public guidance must never include private risk findings or customer data. Follow the shared agent entry protocol in the Golden Path.
