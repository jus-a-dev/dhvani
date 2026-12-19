# Dhvani Front Desk — Project Whitepaper

**Status:** Phase 0 (foundation) in progress, open for contributors. **Licence:** MIT.

## What this is

Dhvani Front Desk is an open-source AI receptionist for small businesses — clinics,
salons, coaching institutes, repair shops, and similar local services. A caller talks
or types to a widget on the business's own website. The agent answers from that
business's own documents and FAQ, checks availability, books appointments, and takes
messages when it can't help — in English or Hindi. The business owner manages all of
this from a dashboard: upload documents, review conversations, see bookings.

The first release is a web widget, not a phone line. That keeps the build simple
while the agent's knowledge and conversation quality mature, and keeps us out of the
telecom and telemarketing rules that apply once a product dials or receives real phone
calls (see [Regulatory posture](#regulatory-posture)).

## The problem

Small businesses lose business to unanswered calls and messages, and a human
receptionist or an answering service is priced for businesses bigger than theirs.
Public pricing pages put AI receptionist plans at roughly $50–200 a month and human
answering services at $175–700 a month in the US; equivalent Indian pricing is less
documented. Either way, the return for a small shop is easy to see: a missed enquiry
is a lost customer, and a $20–50/month or ₹1,000–3,000/month tool that answers
instead is cheap insurance. Existing AI voice platforms (Vapi, Retell, Bland) target
this market but charge per minute of phone time and are built for teams that already
have a telephony budget. Dhvani starts one step earlier: free to try, no phone number
required, answering from the documents the owner already has.

## Why now

Three things make this buildable on a free-tier budget today:

- **LLM inference is cheap.** Groq's free tier serves open models fast enough for a
  conversational agent, and any OpenAI-compatible endpoint (Ollama, vLLM, LM Studio)
  can replace it for a fully local deployment.
- **Retrieval is a solved local problem.** Hybrid dense + BM25 search with a
  cross-encoder reranker runs on a CPU in about a second end to end — demonstrated in
  our companion project, [Simple_RAG](https://github.com/jus-a-dev/Simple_RAG), which
  reaches 95.4% Recall@5 on a 21k-passage benchmark using only open models and a free
  Groq key.
- **Open speech models are commercially usable.** Permissively licensed STT and TTS
  exist for both English and Hindi (for example Kokoro-82M and AI4Bharat's IndicF5 and
  IndicConformer), though their quality and licence terms need a documented benchmark
  before any one is shipped as a default — see the roadmap.

## What Dhvani Front Desk does

1. A business owner signs up, describes their business (hours, services, tone), and
   uploads documents — a price list, a service menu, an FAQ.
2. A caller opens the business's website and talks or types to the embedded widget.
3. The agent answers from the uploaded knowledge, calling tools to check availability,
   book an appointment, or take a message when it can't help.
4. The owner sees every conversation, booking, and message in a dashboard, and can add
   a missed question as a new FAQ entry with one click.
5. Phone and WhatsApp channels, and a calendar integration, are planned for later
   phases once the core agent and voice quality are solid (see the
   [roadmap](roadmap.md)).

## Architecture, in brief

- **Backend:** Django + Django REST Framework as an API only, plus Channels for the
  voice WebSocket; one Python codebase.
- **Frontend:** the owner dashboard and the embeddable widget are built in React
  (plain React or Next.js) and talk to the backend only through its API.
- **Knowledge layer:** the `rag` app from
  [Simple_RAG](https://github.com/jus-a-dev/Simple_RAG), installed as a package rather
  than copied, so fixes and improvements (including multilingual retrieval) benefit
  both projects. Each business is one `owner` in that app's existing per-owner
  filtering — no new multi-tenant storage code needed.
- **LLM:** an OpenAI-compatible client, Groq by default, swappable for any local or
  self-hosted model.
- **Voice:** pluggable STT and TTS providers, chosen by a documented benchmark rather
  than by default, covering both English and Hindi.
- **Storage:** Postgres and Qdrant, both self-hostable; `docker compose up` runs the
  whole stack.

Full detail and the build order are in [`docs/roadmap.md`](roadmap.md).

## Why open source, and why MIT

Dhvani handles business conversations and, soon, voice audio — the kind of product
that benefits from being inspectable rather than opaque. Building in the open also
invites the contributors most likely to make it good: people who care about Hindi and
other Indic-language speech, which is underserved by the big commercial voice
platforms.

We use the MIT licence, matching Simple_RAG, to keep the bar for using or extending
the code as low as possible — including for anyone who wants to host it themselves.
That is a deliberate trade-off: MIT does not stop a competitor from running a
relabeled copy as a paid service, which a copyleft licence (e.g. AGPL) would. We are
choosing to compete on the product, the hosted convenience, and the pace of the
open-source community around it, not on licence-enforced exclusivity.

## Privacy and safety

- Raw audio is never stored unless a business explicitly opts in, with a retention
  limit and delete controls.
- Voice cloning, if added later, is restricted to a user cloning their own voice with
  a live, verified consent step — never a third party's voice.
- Every place data leaves the process (LLM calls, STT/TTS calls, logs) will be
  documented, following the project's own `privacy-audit` process before each
  release.

## Regulatory posture

Outbound AI phone calls and telemarketing carry real compliance weight: the US FCC
treats AI-generated voices as "artificial" under the TCPA, requiring prior consent,
and India's TRAI rules are moving toward treating AI voice agents as automated calls
that must be declared to the telecom operator, on top of DPDP Act consent duties. A
web widget that only responds to a caller who opened it avoids this category of risk
entirely for the first release. Phone and outbound channels, when they arrive, will
get their own compliance review before shipping.

## Status and how to get involved

The backend skeleton is in place (see the README's quick start); this whitepaper and
the [roadmap](roadmap.md) are the starting point. Work is tracked as GitHub issues under
[jus-a-dev/dhvani](https://github.com/jus-a-dev/dhvani), grouped into milestones by
phase, with `good first issue` and `help wanted` labels for newcomers. See
[`CONTRIBUTING.md`](../CONTRIBUTING.md) (added in Phase 0) for the setup and PR
process once it lands, or open an issue to start a conversation.
