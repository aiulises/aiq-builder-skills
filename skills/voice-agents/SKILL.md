---
name: voice-agents
description: Build voice-agent workflows with observable handoffs.
---

# Voice Agents

Map microphone/input, transcription, intent, response, speech output, retries, interruption and human handoff. Distinguish simulated text tests from authenticated microphone and audio proof. Do not make an irreversible domain change from transcript inference alone.

## Realtime, MCP and visual layering
Audit existing adapters before installing frameworks. Share interfaces and test patterns, not product identities or private data. Product authorization is authoritative. Voice and text use the same authorized domain tools and session/case context; no unrestricted MCP, filesystem or database access. Server validates tool name, arguments, tenant and approval; fail closed. Explicit confirmation for consequential actions; ambient speech is not approval. Never claim success without tool result.
Use one session owner and explicit idle/listening/thinking/speaking/tool-running/error/stopped states. Cancel playback and stale responses on interruption; release mic and transport on stop/unmount. Preserve existing workspace, show compact nonblocking status and stop control, use semantic UI events for approved highlights/cards, not arbitrary DOM commands. Respect reduced motion, mobile touch and car-mode no visual interaction while driving.
Test mocked tool roundtrip, denied tool, wrong tenant/product, duplicate session, interruption, reconnect, permission denial, stale response, chat/voice parity, overlay overlap at 390/768/1440, real microphone/playback and latency. Record observed timings, costs and evidence; mock success is not live proof. No new paid API or runtime dependency without approval.
External research candidates (not installed or license-verified): https://github.com/livekit/agent-skills ; https://github.com/pipecat-ai/pipecat ; https://github.com/pipecat-ai/pipecat-mcp-server ; https://github.com/elevenlabs/skills . Verify upstream paths, licenses, security and compatibility before adoption. Keep this existing support skill; no canonical portfolio expansion.
