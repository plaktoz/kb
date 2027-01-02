---
source_url: https://appdevelopermagazine.com/open-weight-hy4.1-flash
author: Trey Abbe
date: 2027-01-02
---

# Open Weight Hy4.1 Flash

Open weight Hy4.1 flash from Tencent Hunyuan arrives with an INT4 version, 220B total parameters with 12B active per token, text and image input, a 1M token context window, and the built-in DFly2.1 speculative decoding drafter.

Tencent's Hunyuan team has released Hy4.1 flash, an open-weight model that the team calls "our most cost-effective Hy model to date." The open-weight Hy4.1 flash release includes the instruct model and an INT4 quantized version, Hy4.1 flash-INT4, posted on Hugging Face, ModelScope, and AtomGit, with the documentation and deployment notes in the official Hy4.1 flash repository (https://github.com/Tencent-Hunyuan/Hy4.1-flash). The Hugging Face model repository was created on December 22, 2026, and updated on December 24.

The headline numbers are unusual. Hy4.1 flash has 220 billion total parameters, including 64 billion Engram parameters, but only 12 billion active parameters per token. It natively accepts text and image inputs, generates text, and supports a context window of up to 1 million tokens, or 1,048,576 tokens to be exact. That combination, a large pool of parameters with a small active slice, is what lets a mixture-of-experts model aim for strong results at a lower inference cost.

## Open Weight Hy4.1 Flash Model Design

The model card lays out the architecture in detail. The 42-layer language backbone consists of one dense feed-forward layer and 41 mixture-of-experts layers, with identity Hyper-Connections (iHC) supporting inter-layer information flow across 4 residual streams. A vision encoder, adapted from SigLIP2-So400m-Patch16-Res512, connects to the backbone through an MLP projector. On top of that, a built-in 5-layer drafter called DFly2.1, with 0.85 billion parameters, supports speculative decoding.

The parameter table splits the total further: 155.5 billion parameters excluding Engram, the vision encoder, and DFly2.1; 63.5 billion Engram parameters; 0.43 billion in the vision encoder; and 0.85 billion in DFly2.1. Activated parameters per token are listed as 11.3 billion for text plus 0.43 billion for vision.

Compared with Hy4, the team lists three notable architectural changes in Hy4.1 flash:

1. Hybrid attention. Sparse attention (IndexPool) and sliding-window attention (SWA) are interleaved at a 1:3 ratio. The backbone has 12 sparse attention layers and 30 sliding-window layers. Sparse layers select up to 2,048 tokens, and the sliding window is a 512-token causal window.

2. LatentMoE. Routed experts operate in a lower-dimensional latent space. Each token activates 16 of 512 routed experts, alongside one shared expert.

3. N-gram embedding (Engram). The backbone is augmented with learned bigram and trigram representations, retrieved through multi-head hash lookups.

There is a lot of engineering packed into those three changes, and most developers will care less about the names than about the result: a model that can take in images and long documents while keeping the active compute per token relatively small.

## What Improved in the Open Weight Hy4.1 Flash Release

The team says that with scaled-up post-training, Hy4.1 flash delivers major gains in knowledge work, frontend development, and computer use. It is also shipping an update to Hy4, its flagship, that reduces overthinking and improves token efficiency. Hy4.1 flash is priced the same as Hy4 flash, and Hy4 pricing is unchanged.

For everyday knowledge work, the team says it brought the WorkBuddy Harness into the reinforcement learning loop and expanded training data across common work tasks. The result, it says, improves task completion while striking a better balance between performance and inference cost. Compared with Hy4 flash, Hy4.1 flash is described as significantly stronger at editing slides, working with documents, and handling spreadsheets.

For frontend development, the team says Hy4.1 flash is much better than Hy4 flash at turning a single prompt into a working frontend, and that it outperforms Hy4 on SVGs, 2D animations, Code2Img, and visual design.

For computer use, the team says computer use with Hy4.1 flash is now available in WorkBuddy. It reports a 74.9 percent task success rate on OSWorld 2.1, up 6.8 points from Hy4 flash. It describes the model as well suited for everyday tasks like web navigation, form filling, and file organization, while multi-app coordination and specialized professional workflows remain active areas of improvement. These are the team's own figures, and they are useful as a guide to where Tencent thinks the model is strong.

The model card also publishes pretrained benchmark tables for the base model, covering knowledge, reasoning, math, code, multilingual, and multimodal tests. It includes a note that the base model was exposed to a large amount of synthetic instruction data during mid-training and occasionally fails to follow the expected answer format in few-shot evaluations, which may distort the scores. That kind of note is worth reading before anyone treats a single benchmark number as the whole story.

## DFly2.1 Speculative Decoding

DFly2.1 is the speculative-decoding drafter built into Hy4.1 flash. It was trained with AngelSpec and built directly on the target model's top-k sparse KV cache. Each draft layer shares the KV cache and the compressed indexer's selection of up to 2,048 positions with its corresponding sparse attention layer. The team lists three advantages: constant cost, because each draft token attends to at most about 2,000 keys regardless of context length; zero extra KV memory, because no separate KV cache is maintained for the drafter; and readiness for prefill-decode disaggregation, because the drafter is not involved in prefill and the transfer adds only one last-layer hidden state.

Speculative decoding uses a small, fast drafter to propose tokens that the main model then checks, which can speed up generation. Keeping the drafter's cost flat as context grows is a practical detail for anyone planning to use the full 1 million token window.

## Running Open Weight Hy4.1 Flash

Developers can load the model for local inference with Transformers, or deploy a server and access it through an OpenAI-compatible API. The model card says support for Hy4.1 flash will be merged into the Transformers main branch soon, and until then it points to a specific pull request commit to install from. The instruct models support a reasoning_effort setting of "high," the default with thinking enabled, or "no_think" for direct responses. The recommended sampling parameters are temperature 0.9 and top_p 1.0.

For production serving, Tencent recommends vLLM or SGLang and links to recipes for both. The vLLM instructions use the prebuilt image vllm/vllm-openai:hy41-flash, with tensor parallelism across 8 GPUs, expert parallelism, speculative decoding with the dfly method, and the hy_v4 tool-call and reasoning parsers. The SGLang instructions use the prebuilt image lmsysorg/sglang:hy4.1-flash, which supports both x86 and Arm. Both examples serve the INT4 model. For compression, the team points to AngelSlim, its toolkit for large model compression, and it provides a finetuning pipeline with a separate guide.

The hardware requirement in those serving examples, 8 GPUs, is a reminder that "flash" here means cost-effective relative to larger models, not something that runs on a laptop. The INT4 quantized release helps, but this is still a model for servers.

## License and Contact

Hy4.1 flash is released under the Tencent Hy License. The license text says it is derived from the Apache License, Version 2.0, with modifications, mainly additional commercial terms for large Model-as-a-Service businesses, and that it is not the Apache License, Version 2.0. Developers planning commercial hosting should read those terms before building a service on the weights. Questions can go to the team's R&D and product email, which the repository lists.

## Where Open Weight Hy4.1 Flash Fits

Hy4.1 flash is aimed at developers who want a capable multimodal model with open weights, long context, and a low active parameter count. The mix of image input, a 1 million token window, and a built-in speculative decoding drafter makes it interesting for document work, frontend generation, and everyday computer-use tasks. As always with a new release, the real test is how it behaves on your own workload, with your own prompts and your own hardware budget. The weights, the INT4 version, and the deployment recipes are available now for anyone who wants to find out.
