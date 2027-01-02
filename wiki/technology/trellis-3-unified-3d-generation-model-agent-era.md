---
type: literature-note
source_url: https://microsoft.github.io/TRELLIS.3/
author: Jianfeng Xiang, Sicheng Xu, Ruicheng Wang, Zelong Lv, Yue Dong, Jiaolong Yang
tags: [3d-generation, generative-models, agents, flow-matching]
date_consumed: 2027-01-02
---

## Summary
TRELLIS.3 is a research 3D generation model that reduces whole-shape generation, region editing, detail refinement, and part creation to one problem: generating geometry within a specified 3D region given conditions. Because training is decoupled from workflow design, creators or agents can compose the same model's operations at inference time, inspecting each result before choosing the next step. It uses a VAE-free explicit displacement field and a 3.88B-parameter sparse Transformer.

## Core Concepts
- **Target-domain generation**: a 3D grid split into 16³-voxel blocks; selected blocks form the target domain Ω, and [[TRELLIS.3]] generates geometry only within Ω.
- **Explicit geometry field**: each voxel stores displacement to the nearest surface, with no inside-outside labels, so it handles open surfaces and [[Non-Manifold Geometry]]; this replaces a [[VAE]] latent.
- **Generative method**: each displacement is encoded as a 4D vector on the unit sphere and trained with [[Flow Matching]].
- **Architecture**: a 3.88B-parameter sparse [[Transformer]] with hierarchical packing and local skip connections.
- **Agentic workflows**: an [[AI Agents]] loop inspects geometry, picks regions and references, and calls the model repeatedly; compared against TRELLIS.2, Pixal3D, Hi3D 1.0, and UltraShape.
- Authors: [[Jianfeng Xiang]] and colleagues at [[Microsoft]].

## Key Takeaways
- **Unified formulation**: Whole-shape, edit, refine, and part tasks all become region-conditioned generation.
- **Decoupling**: Training is separated from workflow design, so composition happens at inference.
- **Coarse-to-fine**: Draft a shape on a coarse grid, then refine only surface blocks on a finer grid.
- **Direct readability**: Generated geometry and existing context share one displacement field, so steps chain.
- **Agent example**: An agent spots fused statue fingers and re-carves only the central shrine.
- **Scale**: 210 single-image 2048³ generations across 14 domains were compared against four baselines.
- **Responsible AI**: Public datasets were reviewed for personal information, though internet-sourced bias may remain.

## 🃏 Review Questions

**Q1**: What is the central idea behind TRELLIS.3?
**A**: Generating a whole shape, editing a region, refining details, and creating a separate part all reduce to generating geometry within a specified 3D region given conditions. One model serves all of them by changing the domain and conditions.

**Q2**: How does TRELLIS.3 represent geometry, and why does that matter?
**A**: Each voxel stores the displacement from its center to the nearest surface, with no inside-outside labels, and the same field is used for generated geometry and existing context. This lets each step read the previous result directly and supports open and non-manifold surfaces.

**Q3**: How can agents use the model in practice?
**A**: At inference time an agent inspects the current geometry, chooses the next region and references, and calls the model again. For example, it re-carves only a statue's shrine, or drafts marketplace blocks together to keep streets connected and then refines individual storefronts.
