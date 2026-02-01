# Custom Prompts for Crime and Punishment

This directory contains custom prompt classes optimized for extracting knowledge from Fyodor Dostoevsky's "Crime and Punishment".

## Prompt Classes

### 1. `ner.py` - Named Entity Recognition
- **Registered name**: `crime_ner`
- **Class**: `CrimeAndPunishmentNERPrompt`
- **Optimizations**:
  - Special handling for Russian character names
  - Focus on literary elements (characters, locations, concepts, events, symbols)
  - Better recognition of philosophical concepts
  - Context-aware descriptions

### 2. `std.py` - Entity Standardization
- **Registered name**: `crime_std`
- **Class**: `CrimeAndPunishmentStandardizationPrompt`
- **Optimizations**:
  - Standardizes Russian name variations (e.g., "Rodya" → "Rodion Romanovich Raskolnikov")
  - Handles character nicknames and full names
  - Resolves location abbreviations
  - Normalizes philosophical concepts

### 3. `triple.py` - Relationship Extraction
- **Registered name**: `crime_triple`
- **Class**: `CrimeAndPunishmentTriplePrompt`
- **Optimizations**:
  - Better extraction of character relationships
  - Captures psychological and moral elements
  - Resolves pronouns to character names
  - Extracts narrative and thematic relationships

## How to Use

The prompts are automatically registered when the `builder/prompt/` directory is imported. Make sure your `indexer.py` includes:

```python
from kag.common.registry import import_modules_from_path
import_modules_from_path(dir_path)  # This imports the prompt directory
```

Then reference them in `kag_config.yaml`:

```yaml
extractor:
  ner_prompt:
    type: crime_ner
  std_prompt:
    type: crime_std
  triple_prompt:
    type: crime_triple
```

## Key Features

1. **Russian Name Handling**: Better recognition and standardization of Russian character names in English translation
2. **Literary Focus**: Optimized for extracting literary elements (quotes, thoughts, symbols, conflicts)
3. **Philosophical Concepts**: Enhanced extraction of moral and philosophical themes
4. **Character Relationships**: Better capture of complex character interactions and motivations

## Customization

You can modify the `template_en` strings in each file to further customize the extraction behavior. The prompts use the same structure as the default KAG prompts but with domain-specific instructions.

