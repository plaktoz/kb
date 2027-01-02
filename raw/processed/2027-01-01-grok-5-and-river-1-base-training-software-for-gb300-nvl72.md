---
source_url: https://www.supercomputing.news/ai/grok-5-river-1-base-gb300-nvl72-training-stacks
author: SCN Staff (The Squad)
date: 2027-01-01
---

# Grok 5 and River-1-Base: Training Software for GB300 NVL72

SpaceXSI reports how close its racks ran to their power rating, while River reports MFU and goodput, two measures the Grok 5 page doesn't give.

## In Brief

SpaceX Super Intelligence launched Grok 5 in beta on December 31, 2026, and said it trained the model on 220,000 NVIDIA GPUs in 11 days.

River AI puts its RuCCL library's cross-rack AllReduce at 1.30 times faster than NCCL 2.29, with 1.92 times lower latency.

Elon Musk said on December 31 that SpaceX's 3.6T run, still in training, was 35% complete, and put its total pretraining time at 18 days.

SpaceX Super Intelligence (SpaceXSI), the SpaceX AI unit formerly known as xAI, launched Grok 5 in beta on December 31, 2026, and said it trained the 1.8-trillion-parameter looped transformer on 220,000 NVIDIA GPUs in 11 days. River AI released River-1-Base the same day, an open-weight mixture-of-experts model with 2.66 trillion parameters, 52.8 billion of them active for each token, and said it trained the model on 2,304 NVIDIA GB300 GPUs, using 1,728 for the 1M-context stage.

Each launch page has a section on how the model was trained. SpaceXSI says Grok 5 is the first model on its new C++ stack, that every critical-path component, including its parallelism strategies and its compute and communication kernels, is built in-house, and that it designs the model architecture for NVIDIA's GB300 NVL72 rack. River says its four-person team wrote a distributed training engine called Cork and a collective library called RuCCL in Rust and CUDA, co-designed specifically for that rack.

Elon Musk's posts on X in the last week of December add a second model on a separate clock. On December 24 he said SpaceX's 3.6-trillion-parameter looped model had started training, and the next day he wrote that it now takes SpaceX only about 20 days to train that model on 220,000 GB300s. On December 31, he said SpaceX's 3.6T run, still in training, was 35% complete, and put its total pretraining time at 18 days. The 20 and 18 days were estimates for the 3.6T run. SpaceXSI reports 11 days for Grok 5.

Both companies say they built training software for the same rack design, but their utilization figures measure different things: SpaceXSI reports rack power against a rating, while River reports model FLOPs utilization (MFU) and goodput. Both report their own training results. River's Hugging Face listing gives the parameter count and checkpoint size but doesn't independently verify training performance.

## One rack at two scales

The GB300 NVL72 is NVIDIA's liquid-cooled rack of 72 Blackwell Ultra GPUs and 36 Grace CPUs, linked by NVLink inside the rack, with an 800 Gb/s ConnectX-8 network connection for each GPU. In NVIDIA's reference architecture, each compute tray holds four GPUs, two Grace CPUs, and four ConnectX-8 adapters, which lines up with the four RDMA rails per node that River describes.

SpaceXSI's reported count of 220,000 GPUs is about 95 times River's 2,304 at 16K context. The Grok 5 page doesn't say which NVIDIA GPU makes up its 220,000; it says the model was designed for the GB300 NVL72, and "220k GB300s" is Musk's wording, used for the 3.6T run.

Neither launch page names a site. SpaceXSI's Colossus page, which calls the cluster the world's largest SI supercomputer, says every Grok model is trained on it and lists Grok 5, though the page's figures describe the original H100 cluster. River's page and model card don't name a cloud, an operator, or a data center. Its cost estimate applies an "example" market rate of $5.45 per hour to roughly 1.38 million GB300 GPU-hours, for about $7.5 million.

## Software written for the rack

SpaceXSI says it schedules operations and batches across each 72-GPU rack to use all the memory and bandwidth available over C2C, NVLink, and RoCE (the CPU-to-GPU link, the GPU fabric inside the rack, and RDMA over Ethernet, respectively). Musk's December 25 post gave the code the credit: "The efficiency of our first principles C/C++ stack is paying off." In the same post he said the JAX stack it replaced couldn't scale beyond about 45,000 GPUs and would have needed more than six months for the 3.6T run, by his estimate.

The Grok 5 page also charts relative training speed in FLOPs per day, on a log scale, for five models on the old and new infrastructure, with Grok 5 plotted between the 10× and 25× marks against Grok 4.5. The chart doesn't say whether the new infrastructure means hardware as well as software. Over the same months, SpaceX was adding buildings at its Colossus 2 campus in Memphis. In its September 16 satellite assessment, Epoch AI identified Building 3 at Colossus 2, known as Minihard, as partly operational. On October 28 it reported additional operating capacity. Musk said in July that Minihard would hold 220,000 GB300s with 800-gigabit NICs.

River's Cork compiles the forward pass, backward pass, optimizer, and collective schedule for all 62 layers into one static CUDA graph per GPU, with no Python in the training loop. RuCCL takes the place of NCCL, NVIDIA's standard collective library, which in River's account claims dozens of the GPU's streaming multiprocessors and contends with concurrent matrix multiplies. RuCCL caps communication at 1 to 16 thread blocks, runs all-to-all on the device inside CUDA graphs without host synchronization, and pipelines reductions across NVLink and the RDMA rails. River puts its RuCCL library's cross-rack AllReduce at 1.30 times faster than NCCL 2.29, with 1.92 times lower latency.

Mixture-of-experts dispatch has drawn other efforts to replace or extend NCCL, among them UCCL-EP and NVIDIA's NCCL EP. Asked on Hacker News whether River would release RuCCL, a commenter posting as ibab replied, "Yes we're considering releasing it as open source soon." River's page says the whole project took roughly 60 days, from dozens of architecture ablations through the engine and library to the full GB300 run, and it doesn't date the run.

## Network links, stragglers, and number formats

The problems the two companies describe overlap, though on the SpaceX side most of the detail comes from Musk and concerns the 3.6T run. Further down the December 25 thread, under an outside estimate of that run's FLOPs and MFU, Musk said it used BF16 as its smallest unit and that an optimally quantized run going down to NVFP4 where possible would be much faster, "especially for improving NVLink and Ethernet throughput, which are major limiting factors (we have plenty of excess compute)." He added that fixing or removing straggler GPUs becomes very hard in large runs.

The same post thanked SpaceX's Starlink software team, saying its experience optimizing network communication between satellites had been invaluable in solving flappy links and cutting packet overhead: "This run would not be possible without using Starlink software for the training networking layer." Link flaps, in which a link drops and comes back, are the fault NVIDIA's Spectrum-X paper treats as a steady-state condition once one job spans hundreds of thousands of GPUs. Musk didn't specify which Starlink software the team used.

SpaceXSI lists RoCE among the links used in training Grok 5. On fault tolerance, it says, "The achieved elasticity and fault tolerance allow all training to run with minimal supervision." The training section gives no arithmetic precision or checkpoint sizes.

River says running the experts in a half-width latent space cuts NVLink dispatch traffic in half. Layers 0 through 50 run their gate and up projections in NVFP4 with stochastic rounding, and layers 51 through 61 switch to MXFP8, over FP32 master weights. For faults, ranks mirror an in-memory snapshot to a buddy rack every few steps. Reloading 22.3 TB that way takes about 500 ms, against more than three minutes from object storage, and a gradient check caught two hardware BF16 bit-flips across 544,577 steps. River's page and model card don't say whether its RDMA rails run over InfiniBand or Ethernet.

## Three measures of how well the hardware ran

SpaceXSI says each GB300 NVL72 rack is rated for 136 kW, that the median rack ran at 86% of its rated power during Grok 5's training, and that its next model is already running at 91%. NVIDIA's reference architecture gives the full rack as requiring up to 142 kW.

A chart Musk posted on December 25 supplies the definitions the page leaves out. It measures AC input power at each rack's power shelves against a 136 kW "MaxP" nameplate, and its footnote defines each value as the median rack's draw while a run was active, counting only samples above 50% of nameplate, across eight data halls in the building the chart labels Minihard. The chart labels the 1.8T run xGift. It ran from 02:15 UTC on December 12 to 23:00 UTC on December 22, about 10.9 days, at a median of 117 kW. That matches Grok 5's reported 11 days and 86% rack power. The 3.6T trace shows 124 kW through December 25. Neither the chart nor the Grok 5 announcement places all 220,000 GPUs in Minihard.

The chart's legend lists six runs in time order at 67%, 63%, 58%, 74%, 86%, and 91% of nameplate, the last for the 3.6T run through December 25.

Musk has argued for power as the yardstick. MFU's "denominator is impossibly high," he wrote on December 26, and the best realistic metric for a given bit width is average and peak power to the training cluster divided by the maximum sustained power that can be delivered. He had also noted that the lowest-precision FLOP in the run was BF16, which he said needs far more power than 8-bit or 4-bit arithmetic.

MFU, as Google's PaLM paper defined it in 2022, is observed throughput as a share of the theoretical maximum at peak FLOPs, counting only the operations the forward and backward passes require. River reports 57.3% BF16-equivalent MFU, about 4,000 tokens per GPU per second, at 16K context, against a dense peak of 2.5 PFLOP/s per GB300. Using River's non-embedding matrix multiplication count of 316.8 GFLOP per token, roughly 4,000 tokens per second per GPU works out to about 1.3 PFLOP/s per GPU, or about half that peak. This calculation excludes the extra work of computing attention scores and applying them to values. PaLM reports MFU both with and without self-attention; River doesn't specify which convention it uses.

River's chart lists a 24.4% pre-optimization baseline on 512 GB300s, 29.2% sustained for River-0-Base on 2,048 GB300s, and 57.3% for River-1-Base. River's December 31 announcement calls its result more than double the MFU of prior open MoE runs on Blackwell racks and lists Marin's Mochi at 21% to 24% on GB200. Open Athena's December 15 post puts Marin at 21.5% at launch, 29.4% at 4K context, and 30.7% at 16K. For a dense model, Meta reported 38% to 43% BF16 MFU for Llama 3.1 405B in 2024 on up to 16,384 H100s, with more than 90% effective training time despite 466 job interruptions in 54 days.

Goodput is a measure of time. River doesn't define it in words; Google Cloud's runtime goodput is the time spent making forward progress as a share of the time when all training resources are available. River reports a steady-state median of 97.7% over rolling 24-hour windows, 99.7% at peak, and 89.7% across all active stages, including live kernel upgrades and neuron revivals.

Rack power share measures electrical draw, MFU measures useful model arithmetic against a peak, and goodput measures time spent making progress; a median rack isn't a fleet average. Neither announcement provides a conversion between those measures. In reply to an outside estimate of the 3.6T run's FLOPs, Musk wrote "~2.5e26" without specifying how he counted them.
