---
source_url: https://microsoft.github.io/TRELLIS.3/
author: Jianfeng Xiang, Sicheng Xu, Ruicheng Wang, Zelong Lv, Yue Dong, Jiaolong Yang
date: 2027-01-02
---

# TRELLIS.3: A Unified 3D Generation Model for the Agent Era

## Composing 3D Workflows with Agents

An agent inspects the current geometry, decides what to change, and invokes TRELLIS.3 to generate or modify the selected region. Each result becomes the starting point for the next operation.

## Flexible Conditioning Interface

Start with the same image. Add clay renders, close-ups, or other views to see how each changes the shape and surface details.

## Composable 3D Operations

Change the target region and its conditions to edit local geometry, create standalone parts, or generate a whole object with the same model.

## Method

TRELLIS.3 decouples model training from workflow design. The model learns to generate geometry within a specified region. At inference time, creators or agents can inspect each result before choosing where to work next, which references to use, and what to keep.

## Unified Target-Domain Generation

Generating a whole shape, editing a region, refining details, and creating a separate part all reduce to one problem: generate geometry within a specified 3D region given a set of conditions.

We divide a 3D grid into blocks of 16³ voxels each. The blocks selected for generation form the target domain Ω. Given this domain and the input conditions, the full sampling process 𝒢θ produces the geometry field GΩout within Ω.

Ω determines where the model can write. Three optional conditions describe what to generate, how to align it in space, and which existing surfaces to continue.

Changing the domain and conditions lets the same model weights serve different tasks and scales. For instance, the model can draft a whole shape on a coarse grid, then refine only the blocks near its surface on a finer grid.

## VAE-Free Explicit Geometry Modeling

Composing operations requires each step to read the previous result directly. TRELLIS.3 uses the same explicit surface displacement field for generated geometry and existing context.

Each voxel stores the displacement from its center to the nearest surface. No inside–outside labels are needed, so the field can represent open surfaces and non-manifold geometry. TRELLIS.3 encodes each displacement as a four-dimensional vector on the unit sphere 𝕊³ and applies flow matching directly to this field.

## Model Architecture

A 3.88B-parameter sparse Transformer processes noisy target blocks alongside clean geometric context. Separate branches supply semantic and spatial cues. Hierarchical packing reduces the number of tokens in the backbone, while local skip connections preserve fine detail for the decoder.

## Composing Workflows at Inference Time

TRELLIS.3 learns individual geometric operations. At inference time, creators or agents can use each result to select the next region, extract a point cloud, render a reference view, or supply geometric context. Arrows labeled TRELLIS.3 indicate calls to the same model.

The same geometric operations can be composed into many workflows. In the opening demonstrations, the agent spots fused fingers on the statue and re-carves only the central shrine. For the marketplace, it drafts several blocks together to keep the streets connected, then refines individual storefronts.

## 210-Case 2048³ Generation Gallery

210 single-image 2048³ geometry generations across 14 domains; click any card to inspect the RGB reference and 4-view clay renders.

## Baseline Visual Comparison

Side-by-side silhouette-aligned clay comparison against TRELLIS.2, Pixal3D, Hi3D 1.0, and UltraShape across all 210 cases.

## Citation

@article{xiang2026trellis3, title={A Unified {3D} Generation Model for the Agent Era}, author={Xiang, Jianfeng and Xu, Sicheng and Wang, Ruicheng and Lv, Zelong and Dong, Yue and Yang, Jiaolong}, journal={arXiv preprint arXiv:2612.49085}, year={2026} }

## Responsible AI Considerations

TRELLIS.3 is purely a research project. Responsible AI considerations were factored into all stages. The datasets used in this paper are public and have been reviewed to ensure there is no personally identifiable information or harmful content. However, as these datasets are sourced from the Internet, potential bias may still be present.
