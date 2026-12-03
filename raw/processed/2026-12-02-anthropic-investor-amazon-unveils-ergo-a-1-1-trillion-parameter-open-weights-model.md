---
source_url: https://analyticsindiamag.com/ai-news/anthropic-investor-amazon-unveils-ergo-a-11-trillion-parameter-open-weights-model
author: Siddharth Jindal
date: 2026-12-02
---

# Anthropic Investor Amazon Unveils Ergo, a 1.1-Trillion-Parameter Open-Weights Model

Amazon has introduced Ergo, an open-weights AI model built for software engineering and agentic workflows, as it looks to expand its presence in the market for models that can execute multi-step tasks.

Announced on December 1 by Amazon Frontier Model Research, Ergo is available under Amazon's open-weights licence, allowing developers to run, fine-tune, modify and redistribute the model, including for commercial applications, subject to its acceptable use policy.

Ergo can be accessed through Amazon Bedrock and SageMaker AI. Developers can also download its weights from Hugging Face and run the model using SGLang or vLLM. It is compatible with coding tools such as Claude Code, Codex, OpenCode and Kiro.

The model has 1.1 trillion parameters, with 55 billion active per token. It supports a 1-million-token context window and can generate outputs of up to 1,28,000 tokens.

"With Ergo, users get a highly capable model along with the control and flexibility of open-weights," Amazon said in its announcement.

Amazon claims Ergo ranks first among US open-weights models across the seven coding benchmarks it reports. On DeepSWE, it scored 74.2, placing second among the models compared, behind Kimi K3.1 Pro, which scored 77.9.

It also secured second place on AutomationBench-AA with a score of 70, compared with Kimi K3.1 Pro's 73.3.

On Terminal-Bench-Science 0.1, Ergo scored 21.3, placing fourth among the models compared.

The company also evaluated Ergo on internal tasks drawn from its businesses, including retail and chip design. On its FMR-Bench AI software engineering evaluation, Ergo scored 65.4, ahead of the open-weights models tested, including Kimi K3.1 Pro at 58.6 and GLM 5.3 at 44.3.

However, it trailed closed-weight models such as Opus 5.5, which scored 85.3, and GPT-6 Astra, which scored 80.8.

Amazon is positioning Ergo around inference speed and operating costs. The model generates more than 400 output tokens per second on Amazon Bedrock, where it runs on the company's Trainium3 chips.

It costs $1 per million input tokens and $3 per million output tokens. Amazon claims the model completes software engineering tasks 50% faster than Kimi K3.1 Pro, while costing around 10% less.

On its internal AI SWE benchmark, Ergo took an average of 14.3 minutes and cost $1.41 per task. Kimi K3.1 Pro took 21.7 minutes and cost $1.58 for the same comparison.

Amazon has also introduced a Turbo mode, which combines Trainium3 with a specialised SRAM-based chip called Trainium3SR. The company claims this configuration can deliver 2,200 output tokens per second, nearly five times the model's standard speed. The feature is currently available in limited preview, with pricing yet to be announced.

Amazon says Ergo can handle multi-step tasks without continuous human intervention. These include writing software, building interactive demonstrations, reviewing documents and processing business workflows.

For deployments through Amazon Bedrock, the company offers zero data retention, meaning prompts and outputs are not stored or used to train models. However, customers running self-hosted versions are responsible for securing their own deployments.

Amazon said it built the infrastructure behind Ergo over 11 months, using GPU clusters for pre-training and a mix of accelerators, including Trainium, for post-training. The model uses a mixture-of-experts architecture, activating only a portion of its total parameters for each token.

The launch also puts Amazon's AI strategy in an interesting position. The company is a major investor in Anthropic.

Amazon invested $5 billion in Anthropic in April, alongside a commitment to invest up to an additional $20 billion in the future. The investment builds on the $8 billion the company had previously invested in Anthropic.

Anthropic develops the Claude family of models, which are released with closed weights. The company's CEO, Dario Amodei, has raised concerns about making powerful AI models open-weight. In a July blog post, he said that such models could pose higher risks because their weights cannot be withdrawn once released, making it difficult to apply safeguards or monitor how they are used.

However, Amodei clarified that Anthropic does not support a blanket ban on open-weights models, describing models without dangerous capabilities as a public good.
