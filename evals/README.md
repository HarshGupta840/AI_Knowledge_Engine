# Chunking Strategy Evaluation — Experimental Findings

## Objective

Evaluate six chunk-size and overlap configurations for semantic retrieval in the TechNova Enterprise Knowledge Intelligence Engine.

## Experimental Setup

- Answerable benchmark questions: 26
- Chunking configurations: 6
- Retrieval depth: Top-5
- Evaluation metrics: Contextual Precision and Contextual Recall
- Judge: OpenRouter LLM through DeepEval
- Total successful metric evaluations: 312
- Failed evaluations: 0

## Results

The 768/100 configuration achieved the highest overall Contextual Precision (0.9147) and Contextual Recall (0.9487).

The 1024/150 configuration achieved strong category-specific results, particularly for multi-hop questions, with Contextual Precision of 0.9833 and Contextual Recall of 1.0000.

The 256/30 configuration produced the weakest overall results, suggesting that aggressive chunk fragmentation may reduce the availability of sufficient contextual information for some queries.

## Preliminary Decision

Select 768/100 as the primary chunking configuration for subsequent development and retain 1024/150 as a comparison baseline.

## Limitations

The benchmark is relatively small and relies on LLM-as-a-judge evaluation. Further experiments are required to validate the result using answer-generation quality, retrieval latency, token consumption, and a larger benchmark.

These findings apply to the current TechNova corpus and experimental setup.
