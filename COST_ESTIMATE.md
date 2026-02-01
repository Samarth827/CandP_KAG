# Cost Estimation for Crime and Punishment Knowledge Graph

## Overview

This document provides cost estimates for building a knowledge graph from "Crime and Punishment" using KAG.

## Book Statistics

- **Approximate word count**: 200,000 - 250,000 words
- **Approximate character count**: 1,200,000 - 1,500,000 characters
- **Typical pages**: 500-600 pages (depending on edition)

## Processing Breakdown

Based on your `kag_config.yaml` settings:

### Text Chunking
- **Split length**: 100,000 characters per chunk
- **Estimated chunks**: ~12-15 chunks for the full book
- **Window length**: 0 (no overlap)

### LLM API Calls Per Chunk

For each chunk, KAG makes multiple API calls:

1. **NER (Named Entity Recognition)**: ~1-2 calls per chunk
   - Extracts entities (Person, Location, Event, etc.)
   - Uses `openie_llm` (qwen2.5-7b-instruct-1m)

2. **Entity Standardization**: ~1 call per chunk
   - Normalizes entity names
   - Uses `openie_llm`

3. **Triple Extraction**: ~1-2 calls per chunk
   - Extracts relationships (subject-predicate-object)
   - Uses `openie_llm`

4. **Vectorization**: ~1 call per chunk
   - Creates embeddings for semantic search
   - Uses `vectorize_model` (BAAI/bge-m3)

### Total API Calls Estimate

- **Total chunks**: ~12-15
- **LLM calls per chunk**: ~4-5 calls
- **Total LLM calls**: ~48-75 calls
- **Vectorization calls**: ~12-15 calls

## Cost Estimation

### Assumptions

**Note**: Actual pricing depends on your API provider. Below are estimates based on typical pricing:

#### For Alibaba Cloud DashScope (qwen2.5-7b-instruct-1m):
- **Input tokens**: ~$0.0001 per 1K tokens
- **Output tokens**: ~$0.0002 per 1K tokens
- **Average tokens per call**: ~2,000-5,000 tokens (input + output)

**Estimated cost per call**: $0.0003 - $0.001
**Total for 48-75 calls**: **$0.014 - $0.075** (~$0.01 - $0.08)

#### For Vectorization (BAAI/bge-m3 via SiliconFlow):
- **Cost per 1K tokens**: ~$0.0001
- **Average tokens per chunk**: ~15,000-20,000 tokens
- **Total for 12-15 chunks**: **$0.018 - $0.030** (~$0.02 - $0.03)

### Total Estimated Cost

**Conservative estimate**: **$0.03 - $0.11** (3-11 cents)
**Realistic estimate**: **$0.05 - $0.15** (5-15 cents)

## Factors That Affect Cost

1. **Text size**: Longer text = more chunks = more API calls
2. **Entity density**: More entities = more processing
3. **API provider**: Different providers have different pricing
4. **Model choice**: Larger models cost more
5. **Retry attempts**: Failed calls may be retried (adds cost)

## Cost Optimization Tips

1. **Use smaller models for extraction**: You're already using `qwen2.5-7b-instruct-1m` which is cost-effective
2. **Adjust chunk size**: Larger chunks = fewer API calls (but may hit context limits)
3. **Monitor token usage**: The indexer logs token statistics after completion
4. **Test on a sample**: Process a single chapter first to estimate costs

## Monitoring Costs

After running the indexer, check the logs for:
```
Token cost: {...}
```

This will show you:
- Total input tokens
- Total output tokens
- Number of API calls
- Actual costs (if your provider reports them)

## Example: Processing a Single Chapter

If you want to test costs first:
- **1 chapter**: ~15,000-20,000 words
- **Estimated chunks**: 1-2 chunks
- **Estimated cost**: **$0.005 - $0.015** (less than 2 cents)

## Important Notes

1. **Free tiers**: Many providers offer free tiers (e.g., DashScope may have free credits)
2. **Rate limits**: Your config has `enable_check: false`, but rate limits may apply
3. **Vectorization**: The BAAI/bge-m3 model is typically cheaper than LLM inference
4. **Storage**: OpenSPG server storage costs are separate (usually minimal for a single book)

## Next Steps

1. **Test with a small sample**: Process 1-2 chapters first
2. **Check your API provider's pricing**: Verify current rates
3. **Monitor the first run**: Check actual token usage in logs
4. **Scale up**: Process the full book once you're comfortable with costs

## Real-World Comparison

For reference, processing a full novel typically costs:
- **Very cheap models**: $0.01 - $0.10
- **Mid-range models**: $0.10 - $1.00
- **Premium models**: $1.00 - $10.00

Your configuration uses cost-effective models, so you should be on the lower end of this range.


