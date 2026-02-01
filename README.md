# KAG Example: Crime and Punishment

This example demonstrates how to build a Knowledge Asset Graph (KAG) for Fyodor Dostoevsky's novel "Crime and Punishment" using OpenSPG's KAG framework.

## Overview

The schema is designed to capture:
- **Characters (Person)**: Main characters like Raskolnikov, Sonya, Porfiry, etc. with their relationships
- **Locations**: Places in St. Petersburg where events occur
- **Events**: Key plot events including the murder, confessions, and interactions
- **Concepts**: Philosophical and moral concepts discussed in the novel
- **Objects**: Significant items like the axe, pawnbroker's items, etc.
- **Quotes**: Important quotations from characters
- **Thoughts**: Internal monologues and philosophical reflections
- **Symbols**: Symbolic elements in the narrative
- **Conflicts**: Various conflicts between characters and ideas

## Important Note on Russian Names

The text is in English but contains Russian names (e.g., Raskolnikov, Marmeladov, Porfiry Petrovich). The schema is configured with `language: en` to handle English text properly, while the Chinese labels in the schema (e.g., `Person(人物)`) are metadata labels that won't interfere with processing Russian names in English text.

## Prerequisites

1. Install KAG and OpenSPG server following the [Quick Start Guide](https://openspg.yuque.com/ndx6g9/cwh47i/rs7gr8g4s538b1n7)
2. Ensure you have API keys configured for:
   - LLM models (for extraction and chat)
   - Vectorization model

## Setup Steps

### Step 1: Configure API Keys (via .env)

API keys are read from environment variables. Use the project root `.env` file:

1. In the **project root** (btp), edit `.env` and set your OpenRouter API key:
   ```bash
   OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
   ```
2. Get a key at [OpenRouter](https://openrouter.ai/keys).
3. Install `python-dotenv` so the indexer can load `.env`:
   ```bash
   pip install python-dotenv
   ```

The same key is used for `openie_llm`, `chat_llm`, and `vectorize_model` in `kag_config.yaml` (they use `{{ OPENROUTER_API_KEY }}`). Do not commit `.env` or your real key.

### Step 2: Initialize the Project

Navigate to the project directory and restore the project:

```bash
cd crime_and_punishment
knext project restore --host_addr http://127.0.0.1:8887 --proj_path .
```

### Step 3: Commit the Schema

Submit the schema to OpenSPG:

```bash
knext schema commit
```

### Step 4: Prepare the Book Text

Place the English text of "Crime and Punishment" in `builder/data/` directory. You can use:
- A single `.txt` file (e.g., `crime_and_punishment.txt`)
- Multiple text files if you want to process by chapters

**Note**: The text should be in plain text format (.txt). If you have a PDF or other format, convert it to text first.

### Step 5: Build the Knowledge Graph

Run the indexer to extract knowledge from the text:

```bash
cd builder
python indexer.py
cd ..
```

This will:
1. Read the text files from `builder/data/`
2. Extract entities (characters, locations, events, etc.)
3. Extract relationships between entities
4. Build the knowledge graph in OpenSPG

### Step 6: Query the Knowledge Graph

You can now query the knowledge graph using the KAG solver. Example queries:

- "Who is Raskolnikov?"
- "What events involve Sonya?"
- "What are the main conflicts in the novel?"
- "What philosophical concepts are discussed?"

## Schema Details

### Entity Types

1. **Person**: Characters with properties like name, alias, description, role, occupation
2. **Location**: Places with address, city, type information
3. **Event**: Plot events with participants, time, location, significance
4. **Concept**: Philosophical and moral concepts
5. **Object**: Physical items significant to the plot
6. **Date**: Temporal references
7. **Quote**: Important quotations
8. **Thought**: Internal thoughts and reflections
9. **Symbol**: Symbolic elements
10. **Conflict**: Conflicts between characters or ideas

### Relationships

The schema includes relationships such as:
- Person knows/relatedTo Person
- Person livesAt/worksAt/visits Location
- Event involves Person and Location
- Concept exemplifiedBy/discussedBy Person
- Object ownedBy/usedBy Person
- And more...

## Configuration

The `kag_config.yaml` file is configured with:
- **Language**: `en` (English) - important for processing English text with Russian names
- **Namespace**: `CrimeAndPunishment`
- **Project ID**: `3` (update if needed)

## Troubleshooting

### Russian Names Not Recognized

If Russian names are not being properly extracted:
1. Ensure the LLM model supports English text processing
2. The schema uses English language setting which should handle Russian names in English text
3. You may need to adjust the `recognition_threshold` in entity_linking settings

### Schema Issues

If you encounter schema-related errors:
1. Verify the schema file syntax is correct
2. Ensure all entity types are properly defined
3. Check that relationships reference valid entity types

## Next Steps

After building the knowledge graph, you can:
1. Create custom prompts for better extraction
2. Add domain-specific knowledge injection
3. Build a Q&A interface using the solver
4. Extend the schema with additional entity types as needed

## References

- [OpenSPG Documentation](https://openspg.yuque.com/ndx6g9/cwh47i)
- [KAG Framework Documentation](https://openspg.yuque.com/ndx6g9/cwh47i/fiq6zum3qtzr7cne)


