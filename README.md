# Awesome Cerebras [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of resources for building on Cerebras: the inference cloud, wafer-scale programming with the Cerebras SDK and CSL, training with the Model Zoo, open models, research papers and community.

Cerebras builds the Wafer-Scale Engine, a single-wafer AI processor, and runs a fast inference cloud on it. This list collects official docs and tools alongside the community and research work that is otherwise scattered across GitHub, arXiv and supercomputing centres.

This list is community-maintained and is not affiliated with or endorsed by Cerebras Systems. Links were last reviewed on 2026-12-02; a weekly CI job flags broken ones.

## Contents

- [Official Resources](#official-resources)
- [Inference](#inference)
  - [Getting Started](#getting-started)
  - [Client Libraries](#client-libraries)
  - [Framework Integrations](#framework-integrations)
  - [Gateways and Observability](#gateways-and-observability)
  - [Coding Tools](#coding-tools)
  - [Examples and Apps](#examples-and-apps)
- [Wafer-Scale Programming](#wafer-scale-programming)
  - [SDK Documentation](#sdk-documentation)
  - [Compilers and Libraries](#compilers-and-libraries)
  - [Kernels and Applications](#kernels-and-applications)
  - [Developer Tools](#developer-tools)
  - [Tutorials](#tutorials)
- [Training and Model Zoo](#training-and-model-zoo)
- [Open Models and Datasets](#open-models-and-datasets)
- [Research Papers](#research-papers)
  - [Language Models](#language-models)
  - [Scientific Computing](#scientific-computing)
  - [Compilers and Systems](#compilers-and-systems)
- [Hardware Access](#hardware-access)
- [Programmes and Funding](#programmes-and-funding)
- [Learning](#learning)
- [Community](#community)

## Official Resources

- [Developer documentation hub](https://docs.cerebras.ai) - Entry point to the inference, SDK and training docs.
- [Inference documentation](https://inference-docs.cerebras.ai) - Guides, model catalog and API reference for the cloud API.
- [SDK documentation](https://sdk.cerebras.ai) - Guides, CSL language reference and host APIs for writing your own kernels.
- [Training documentation](https://training-docs.cerebras.ai) - Model Zoo, PyTorch integration and cluster workflows for training and fine-tuning.
- [Cerebras on GitHub](https://github.com/Cerebras) - Official repositories.
- [Cerebras Research on GitHub](https://github.com/CerebrasResearch) - Code released with Cerebras research papers.
- [Cerebras on Hugging Face](https://huggingface.co/cerebras) - Open model weights and datasets.
- [CS-4 system](https://cerebras.ai/cs4) - Rack-scale system with three WSE-3 Turbo wafers.
- [Introducing CS-4](https://cerebras.ai/blog/introducing-cerebras-cs-4) - Launch post for the fourth-generation system, August 2026.
- [Hot Chips 2026 deep dive](https://cerebras.ai/blog/ultrafast-frontier-inference-cerebras-deep-dive-at-hot-chips-2026) - Power delivery, cooling and rack design behind CS-4 and the Nexus platform.
- [Service status](https://status.cerebras.ai) - Live status of Cerebras Inference.

## Inference

### Getting Started

- [Quickstart](https://inference-docs.cerebras.ai/quickstart) - Make a first API call in a few minutes.
- [Model catalog](https://inference-docs.cerebras.ai/models/overview) - Available models with speeds, context lengths and per-tier limits.
- [Choose a model](https://inference-docs.cerebras.ai/models/choose-a-model) - Pick a model by use case.
- [OpenAI compatibility](https://inference-docs.cerebras.ai/resources/openai) - Point existing OpenAI clients at the Cerebras endpoint.
- [Designing for Cerebras](https://inference-docs.cerebras.ai/resources/designing-for-cerebras) - Product patterns that take advantage of very fast generation.
- [Rate limits](https://inference-docs.cerebras.ai/support/rate-limits) - Request and token limits per tier, applied per organisation.
- [Pricing](https://inference-docs.cerebras.ai/support/pricing) - Per-token prices by model and tier.
- [Structured outputs](https://inference-docs.cerebras.ai/capabilities/structured-outputs) - Constrain responses to a JSON schema.
- [Tool calling](https://inference-docs.cerebras.ai/capabilities/tool-use) - Let models call your functions.
- [Prompt caching](https://inference-docs.cerebras.ai/capabilities/prompt-caching) - Reuse shared prompt prefixes to cut latency and cost.
- [Batch API](https://inference-docs.cerebras.ai/capabilities/batch) - Run large offline jobs from uploaded files.
- [Dedicated Inference](https://inference-docs.cerebras.ai/dedicated/overview) - Reserved capacity, extra model families and your own model versions.
- [Change log](https://inference-docs.cerebras.ai/support/change-log) - Model launches and API changes.
- [Deprecations](https://inference-docs.cerebras.ai/support/deprecation) - Model retirement schedule.

### Client Libraries

- [cerebras-cloud-sdk-python](https://github.com/Cerebras/cerebras-cloud-sdk-python) - Official Python SDK.
- [cerebras-cloud-sdk-node](https://github.com/Cerebras/cerebras-cloud-sdk-node) - Official TypeScript and Node.js SDK.
- [go-cerebras](https://github.com/psyb0t/go-cerebras) - Unofficial Go client generated from the official OpenAPI spec.
- [cerebras-rs](https://github.com/nikothomas/cerebras-rs) - Unofficial Rust SDK.
- [cerebras-cloud-sdk-dotnet](https://github.com/josago97/cerebras-cloud-sdk-dotnet) - Unofficial .NET SDK.
- [llm-cerebras](https://github.com/irthomasthomas/llm-cerebras) - Plugin for the `llm` command-line tool.

### Framework Integrations

- [All integrations](https://inference-docs.cerebras.ai/integrations) - Official list, including voice, data and low-code tools not repeated here.
- [LangChain](https://inference-docs.cerebras.ai/integrations/langchain) - Chains and agents on Cerebras models.
- [langchain-cerebras](https://github.com/langchain-ai/langchain-cerebras) - LangChain partner package.
- [LangGraph](https://inference-docs.cerebras.ai/integrations/langgraph) - Stateful agent graphs.
- [LlamaIndex](https://inference-docs.cerebras.ai/integrations/llamaindex) - Retrieval-augmented generation and agents.
- [Vercel AI SDK](https://inference-docs.cerebras.ai/integrations/vercel-ai-sdk) - TypeScript apps with streaming UIs.
- [Pydantic AI](https://inference-docs.cerebras.ai/integrations/pydantic-ai) - Type-safe Python agents.
- [Instructor](https://inference-docs.cerebras.ai/integrations/instructor) - Structured extraction with Pydantic models.
- [CrewAI](https://inference-docs.cerebras.ai/integrations/crewai) - Teams of cooperating agents.
- [AG2](https://inference-docs.cerebras.ai/integrations/ag2) - Multi-agent conversation framework.
- [Agno](https://inference-docs.cerebras.ai/integrations/agno) - Agent framework with memory and tools.
- [Browser-Use](https://inference-docs.cerebras.ai/integrations/browser-use) - Agents that drive a web browser.
- [Stagehand](https://inference-docs.cerebras.ai/integrations/stagehand) - Browser automation with natural-language steps.
- [LiveKit](https://inference-docs.cerebras.ai/integrations/livekit) - Real-time voice agents.
- [Milvus](https://inference-docs.cerebras.ai/integrations/milvus) - Vector search for retrieval pipelines.
- [Dify](https://inference-docs.cerebras.ai/integrations/dify) - Low-code platform for LLM apps.
- [n8n-cerebras](https://github.com/kevint-cerebras/n8n-cerebras) - Cerebras node for n8n workflows.
- [cerebras-dataiku-plugin](https://github.com/Cerebras/cerebras-dataiku-plugin) - Dataiku plugin.

### Gateways and Observability

- [OpenRouter](https://inference-docs.cerebras.ai/integrations/openrouter) - Pay-per-token access through OpenRouter.
- [Hugging Face Inference Providers](https://inference-docs.cerebras.ai/integrations/huggingface) - Call Cerebras from Hugging Face clients.
- [LiteLLM](https://inference-docs.cerebras.ai/integrations/litellm) - One interface over many providers.
- [Portkey](https://inference-docs.cerebras.ai/integrations/portkey) - AI gateway with routing and guardrails.
- [Cloudflare AI Gateway](https://inference-docs.cerebras.ai/integrations/cloudflare-ai-gateway) - Caching, rate limiting and analytics in front of the API.
- [AWS Marketplace](https://inference-docs.cerebras.ai/integrations/aws-marketplace) - Buy Cerebras Inference through an AWS account.
- [Langfuse](https://inference-docs.cerebras.ai/integrations/langfuse) - Open-source tracing and evaluation.
- [Arize Phoenix](https://inference-docs.cerebras.ai/integrations/arize-phoenix) - Tracing and evaluation.
- [Braintrust](https://inference-docs.cerebras.ai/integrations/braintrust) - Evals and logging.
- [Helicone](https://inference-docs.cerebras.ai/integrations/helicone) - Request logging and cost tracking.
- [Weave](https://inference-docs.cerebras.ai/integrations/weave) - Tracing from Weights & Biases.

### Coding Tools

- [Cerebras Code](https://www.cerebras.ai/code) - Flat-rate coding plans for your own editor; check the page for current availability.
- [vscode-cerebras-chat](https://github.com/Cerebras/vscode-cerebras-chat) - Official VS Code extension.
- [Cline](https://inference-docs.cerebras.ai/integrations/cline) - Autonomous coding agent for VS Code.
- [Aider](https://inference-docs.cerebras.ai/integrations/aider) - Pair programming in the terminal.
- [OpenCode](https://inference-docs.cerebras.ai/integrations/opencode) - Open-source terminal coding agent.
- [Kilo Code](https://inference-docs.cerebras.ai/integrations/kilocode) - Coding agent for VS Code.
- [cerebras-code-monitor](https://github.com/nathabonfim59/cerebras-code-monitor) - Track Cerebras Code usage limits in real time.

### Examples and Apps

- [inference-examples](https://github.com/Cerebras/inference-examples) - Official example apps for the Inference API.
- [Inference cookbook](https://inference-docs.cerebras.ai/cookbook) - Recipes for agents, voice, research and retrieval.
- [Realtime voice translation agent](https://inference-docs.cerebras.ai/cookbook/agents/realtime-voice-translation) - Speech-to-speech translation recipe.
- [Build your own Perplexity](https://inference-docs.cerebras.ai/cookbook/agents/build-your-own-perplexity) - Search-grounded answer engine with Exa.
- [Gist memory ReadAgent](https://inference-docs.cerebras.ai/cookbook/agents/gist-memory) - Summarise and search documents longer than the context window.
- [cerebras-openrouter-hackathon-rag-system](https://github.com/colesmcintosh/cerebras-openrouter-hackathon-rag-system) - Retrieval system over the Cerebras docs, built at a hackathon.

## Wafer-Scale Programming

The Cerebras SDK lets you write your own kernels in CSL, a C-like dataflow language, and run them on a free fabric simulator or on real systems.

### SDK Documentation

- [Request SDK access](https://cerebras.ai/developers/sdk-request) - Download the SDK container with the fabric simulator.
- [Installation guide](https://sdk.cerebras.ai/installation-guide) - Set up the container on Linux or an Apple Silicon Mac.
- [Wafer-Scale Engine architecture](https://sdk.cerebras.ai/computing-with-cerebras) - Mental model of processing elements, the fabric and host interaction.
- [Build a GEMV kernel](https://sdk.cerebras.ai/csl/tutorials/gemv-00-basic-syntax) - Tutorial series from basic syntax to multiple PEs, routes and fabric DSDs.
- [CSL language reference](https://sdk.cerebras.ai/csl/language_index) - Syntax, types, comptime, builtins and task execution.
- [Data structure descriptors](https://sdk.cerebras.ai/csl/language/dsds) - The core abstraction for vector memory and fabric operations.
- [CSL libraries](https://sdk.cerebras.ai/csl/language/libraries) - Libraries that ship with the SDK.
- [SdkRuntime API](https://sdk.cerebras.ai/api-docs/sdkruntime-api) - Python host API for loading kernels and moving data.
- [Running on a Wafer-Scale Cluster](https://sdk.cerebras.ai/appliance-mode) - Appliance mode for running SDK programs on real systems.
- [Debugging guide](https://sdk.cerebras.ai/debug/debugging) - The csdb debugger, the SDK GUI and simulator logs.
- [Release notes](https://sdk.cerebras.ai/sdk-release-notes/sdk-rel-notes-cumulative) - Changes across SDK versions; backward compatibility is not guaranteed.
- [SDK publications](https://sdk.cerebras.ai/research/publications) - Official list of papers that use the SDK.
- [sdk-examples](https://github.com/Cerebras/sdk-examples) - Official CSL examples and benchmarks, from single-PE programs to full-wafer solvers.

### Compilers and Libraries

- [spada](https://github.com/spcl/spada) - Language and compiler for spatial dataflow architectures such as the WSE.
- [spatial-collectives](https://github.com/spcl/spatial-collectives) - Reduce and AllReduce collectives for the WSE.
- [WaferLLM](https://github.com/MeshInfra/WaferLLM) - LLM inference system designed for wafer-scale chips.
- [WSE_FE](https://github.com/dirk-netl/WSE_FE) - Python API for solving field equations on the WSE.
- [CereMath](https://github.com/ElBi21/CereMath) - Machine learning kernels for the WSE, built as a BSc thesis.
- [csl-pp-cgo27-artifact](https://github.com/esa-tu-darmstadt/csl-pp-cgo27-artifact) - Artifact for the CGO '27 paper on structured coroutines for the WSE.
- [isca2026-busybarn-artifact](https://github.com/redbird-arch/isca2026-busybarn-artifact) - Mapping, communication and fault-tolerance optimisations for wafer-scale LLM inference.

### Kernels and Applications

- [CereBench](https://github.com/llnl/CereBench) - HPC benchmarks for the WSE from Lawrence Livermore National Laboratory.
- [GLOW](https://github.com/Sameeranjoshi/GLOW) - Geometric multigrid solver for the 3D Poisson equation on WSE-3.
- [SpMM_Cerebras](https://github.com/pr0f3ss/SpMM_Cerebras) - Sparse matrix multiplication algorithms for WSE-2.
- [mc_on_accelerators](https://github.com/hpc-science/mc_on_accelerators) - Monte Carlo cross-section lookup kernel in CSL, with a CUDA comparison.
- [Matrix-algorithms-in-cerebras](https://github.com/apdelsm/Matrix-algorithms-in-cerebras) - Matrix decomposition and multiplication on the WSE.
- [simulated-annealing-on-wse](https://github.com/fixstars/simulated-annealing-on-wse) - Simulated annealing on the WSE.
- [wse-async-ga](https://github.com/mmore500/wse-async-ga) - Kernel for evolution simulations and genetic algorithms.
- [cerebras-kernel-challenge](https://github.com/kevint-cerebras/cerebras-kernel-challenge) - Public kernel hiring challenge: a Top-K nearest-neighbour search.

### Developer Tools

- [cerebras-simtracer](https://github.com/esa-tu-darmstadt/cerebras-simtracer) - Turn simulator traces into flamegraphs in speedscope.
- [cerebras-csl-skills](https://github.com/pedronahum/cerebras-csl-skills) - Claude Code skills for writing CSL kernels.

### Tutorials

- [AIaccelerators-SC24-tutorial](https://github.com/argonne-lcf/AIaccelerators-SC24-tutorial) - Argonne's SC24 tutorial on AI accelerators, including Cerebras.
- [SCI2025_CerebrasWSE_HaloEx](https://github.com/amartyadav/SCI2025_CerebrasWSE_HaloEx) - Tutorial on efficient halo exchange on WSE-3.
- [ALCF CSL guide](https://docs.alcf.anl.gov/ai-testbed/cerebras/csl/) - Run SDK programs on the simulator and in appliance mode at Argonne.
- [Supercharge your HPC research with the Cerebras SDK](https://www.cerebras.ai/blog/supercharge-your-hpc-research-with-the-cerebras-sdk) - SDK overview with research highlights.

## Training and Model Zoo

- [modelzoo](https://github.com/Cerebras/modelzoo) - Official PyTorch reference models, data tools and configs for Wafer-Scale Clusters.
- [Model Zoo overview](https://training-docs.cerebras.ai/rel-2.10.0/model-zoo/model-zoo-overview) - How the Model Zoo is organised and how to port your own models.
- [Fine-tune your first model](https://training-docs.cerebras.ai/rel-2.8.0/getting-started/fine-tune-your-first-model) - Preprocess data, fine-tune and convert checkpoints to and from Hugging Face.
- [ALCF getting started](https://docs.alcf.anl.gov/ai-testbed/cerebras/getting-started/) - Connect to Argonne's CS-3 cluster and run jobs.
- [ALCF example programs](https://docs.alcf.anl.gov/ai-testbed/cerebras/example-programs/) - BERT, GPT-J and other Model Zoo runs with the cszoo CLI.
- [gigaGPT](https://github.com/Cerebras/gigaGPT) - Small code base for training large GPT models.
- [DocChat](https://github.com/Cerebras/DocChat) - Recipe for a conversational document QA model trained in a few hours.
- [online-normalization](https://github.com/Cerebras/online-normalization) - Companion code for the Online Normalization paper.
- [Sparse-IFT](https://github.com/CerebrasResearch/Sparse-IFT) - Sparse iso-FLOP transformations for training efficiency.
- [nanoGNS](https://github.com/CerebrasResearch/nanoGNS) - Minimal per-example gradient-norm methods for measuring gradient noise scale.
- [reap](https://github.com/CerebrasResearch/reap) - Router-weighted Expert Activation Pruning for compressing mixture-of-experts models.

## Open Models and Datasets

- [REAP model collection](https://huggingface.co/collections/cerebras/cerebras-reap) - Expert-pruned versions of large MoE models such as GLM-4.7, MiniMax-M2.5 and Qwen3-Coder.
- [Llama3-DocChat-1.0-8B](https://huggingface.co/cerebras/Llama3-DocChat-1.0-8B) - Conversational document QA model.
- [BTLM-3B-8K base](https://huggingface.co/cerebras/btlm-3b-8k-base) - 3B model with 8K context trained on SlimPajama.
- [SlimPajama-627B](https://huggingface.co/datasets/cerebras/SlimPajama-627B) - Cleaned and deduplicated 627B-token pretraining corpus.
- [ExomeBench dataset](https://huggingface.co/datasets/cerebras/exome_bench) - Benchmark for clinical genomics.
- [exome_bench](https://github.com/Cerebras/exome_bench) - Code for the ExomeBench benchmark.
- [Synth-Long-SFT32K](https://huggingface.co/datasets/cerebras/Synth-Long-SFT32K) - Synthetic long-context fine-tuning dataset.

## Research Papers

### Language Models

- [Cerebras-GPT](https://arxiv.org/abs/2304.03208) - Open compute-optimal models from 111M to 13B parameters trained on a Wafer-Scale Cluster.
- [BTLM-3B-8K](https://arxiv.org/abs/2309.11568) - 7B-class performance in a 3B-parameter model.
- [REAP the Experts](https://arxiv.org/abs/2510.13999) - Why pruning beats merging for one-shot MoE compression (ICLR 2026).
- [WaferLLM: Large Language Model Inference at Wafer Scale](https://arxiv.org/abs/2502.04563) - Inference system design for wafer-scale chips (OSDI '25).
- [MeshRT](https://arxiv.org/abs/2611.08508) - Compile-time governed wafer-scale runtime for low-latency inference (SOSP '26).
- [Benchmarking the Performance of Large Language Models on the Cerebras Wafer Scale Engine](https://arxiv.org/abs/2409.00287) - Training and inference measurements on WSE-2.

### Scientific Computing

- [Fast Stencil-Code Computation on a Wafer-Scale Processor](https://arxiv.org/abs/2010.03660) - BiCGStab at 0.86 PFLOPS on a single CS-1.
- [Scalable Distributed High-Order Stencil Computations](https://arxiv.org/abs/2204.03775) - Stencil algorithm with TotalEnergies that turns a memory-bound workload compute-bound on WSE-2 (SC22).
- [Wafer-Scale Fast Fourier Transforms](https://arxiv.org/abs/2209.15040) - 1D, 2D and 3D FFTs on CS-2 (ICS '23).
- [Slide FFT on a homogeneous mesh in wafer-scale computing](https://arxiv.org/abs/2401.05427) - FFTs for low signal-to-noise searches in astronomy.
- [Efficient algorithms for Monte Carlo particle transport on AI accelerator hardware](https://arxiv.org/abs/2311.01739) - Computer Physics Communications, 2024.
- [Breaking the Molecular Dynamics Timescale Barrier Using a Wafer-Scale System](https://arxiv.org/abs/2405.07898) - Molecular dynamics with one core per atom, with Sandia, Livermore and Los Alamos.
- [Breaking the mold](https://arxiv.org/abs/2411.10532) - Follow-up molecular dynamics work reaching over a million steps per second.
- [Matrix-Free Finite Volume Kernels on a Dataflow Architecture](https://arxiv.org/abs/2408.03452) - Carbon storage simulation kernels (SC24).
- [Near-Optimal Wafer-Scale Reduce](https://arxiv.org/abs/2404.15888) - Performance model and new Reduce and AllReduce algorithms (HPDC '24).
- [Trackable Agent-based Evolution Models at Wafer Scale](https://arxiv.org/abs/2404.10861) - Digital evolution experiments on the WSE (ALIFE 2024).
- [Exploring Sparse Matrix Multiplication Operations on Cerebras CS-3 Platforms](https://arxiv.org/abs/2604.27985) - Sparse kernels on CS-3 (SC26 Workshops).
- [Stencil Computations on Cerebras Wafer-Scale Engine](https://arxiv.org/abs/2605.07954) - Stencil study, 2026 preprint.

### Compilers and Systems

- [An MLIR Lowering Pipeline for Stencils at Wafer-Scale](https://arxiv.org/abs/2601.17754) - Compile stencil DSLs to CSL through MLIR and xDSL (ASPLOS '26).
- [SpaDA: A Spatial Dataflow Architecture Programming Language](https://arxiv.org/abs/2511.09447) - Language design for spatial dataflow chips (SC26).
- [Fabrica](https://arxiv.org/abs/2608.25124) - Agentic CUDA-to-CSL translation and optimisation (SC26 Workshops).
- [TensorFlow as a DSL for stencil-based computation on the Cerebras WSE](https://arxiv.org/abs/2210.04795) - Early EPCC study on CS-1.
- [A System Level Compiler for Massively-Parallel, Spatial, Dataflow Architectures](https://arxiv.org/abs/2506.15875) - Compiler design for spatial dataflow hardware.

## Hardware Access

- [Cerebras Cloud](https://cloud.cerebras.ai) - Self-serve inference API with a free trial credit.
- [EIDF Cerebras service](https://docs.eidf.ac.uk/services/cerebras/access/) - Four CS-3 systems at EPCC in Edinburgh; access by arrangement through the EIDF portal.
- [ALCF AI Testbed](https://alcf.anl.gov/support-center/facility-updates/cerebras-cs-3-and-sambanova-sn40l-systems-now-available-users) - CS-3 cluster at Argonne for research projects with an allocation.
- [PSC Neocortex](https://www.psc.edu/resources/neocortex/) - CS-3 at the Pittsburgh Supercomputing Center, free for non-proprietary research.
- [Neocortex allocations](https://www.psc.edu/resources/neocortex/allocations/) - Eligibility and how to apply.
- [Helmut Schmidt University CS-3](https://www.hsu-hh.de/hpccp/installation-process-cerebras-cs-3/) - Two-node CS-3 installation in Hamburg.

## Programmes and Funding

- [Early Access Program](https://www.cerebras.ai/early-access) - Private preview of new models, free credits and a showcase for demos.
- [Ambassador Program](https://www.cerebras.ai/ambassadors) - Compute credits and an event budget for running Cafe Compute meetups in your city.
- [Startup Deal](https://www.cerebras.ai/startup-deal) - Up to $22.5k of inference credits plus priority support for startups.
- [Internships](https://www.cerebras.ai/interns) - Student internships lasting 12 weeks to 18 months.
- [Careers](https://www.cerebras.ai/join-us) - Open roles at Cerebras.
- [Inference Research Grant](https://cerebras.ai/blog/grantfrp) - Credit grants for faculty-led research; the 2024–25 round is closed.

## Learning

- [Fast LLM Inference with Cerebras](https://www.deeplearning.ai/courses/fast-llm-inference-with-cerebras) - DeepLearning.AI short course.
- [Neocortex training](https://www.psc.edu/resources/neocortex/neocortex-training/) - Training materials from the Pittsburgh Supercomputing Center.
- [Cerebras blog](https://www.cerebras.ai/blog) - Launches, research and technical deep dives.

## Community

- [Discord](https://discord.com/invite/ZqvYS2e2rY) - Main developer chat, where online hackathons run.
- [Discourse forum](https://discourse.cerebras.net) - Long-form questions and answers, mainly for SDK users.
- [Events](https://www.cerebras.ai/events) - Meetups, conferences and webinars. Currently, redirecting to https://www.cerebras.ai.
- [YouTube](https://www.youtube.com/@Cerebras) - Talks and demos.
- [X](https://x.com/Cerebras) - Announcements.
- [r/Cerebras](https://www.reddit.com/r/Cerebras/) - Community-run subreddit.

## Contributing

Contributions are welcome. Read the [contribution guidelines](contributing.md) first.
