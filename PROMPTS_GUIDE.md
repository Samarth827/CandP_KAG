# Knowledge Extractor Prompts Guide

## Location

The prompts for the knowledge extractor are located in the KAG framework at:

```
KAG/kag/builder/prompt/default/
```

## Three Main Prompts

Your `kag_config.yaml` uses three prompts for knowledge extraction:

### 1. NER Prompt (Named Entity Recognition)
- **Config name**: `ner_prompt: type: default_ner`
- **File location**: `KAG/kag/builder/prompt/default/ner.py`
- **Class**: `OpenIENERPrompt`
- **Purpose**: Extracts entities (Person, Location, Event, etc.) from text
- **Output**: List of entities with name, type, category, and description

**What it does**:
- Identifies all important entities in the text
- Categorizes them according to your schema (Person, Location, Event, Concept, etc.)
- Provides descriptions based on context and knowledge
- Returns entities in JSON format

### 2. Standardization Prompt (Entity Standardization)
- **Config name**: `std_prompt: type: default_std`
- **File location**: `KAG/kag/builder/prompt/default/std.py`
- **Class**: `OpenIEEntitystandardizationdPrompt`
- **Purpose**: Normalizes entity names to official/canonical forms
- **Output**: Entities with official names

**What it does**:
- Takes extracted entities (which may be abbreviations, aliases, or slang)
- Provides official/canonical names
- Eliminates ambiguity (e.g., "House" → "United States House of Representatives")
- Ensures entities with the same meaning have ONE official name

### 3. Triple Extraction Prompt (Relationship Extraction)
- **Config name**: `triple_prompt: type: default_triple`
- **File location**: `KAG/kag/builder/prompt/default/triple.py`
- **Class**: `OpenIETriplePrompt`
- **Purpose**: Extracts relationships between entities (subject-predicate-object)
- **Output**: List of triples [subject, predicate, object]

**What it does**:
- Extracts relationships from text
- Creates triples connecting entities
- Resolves pronouns to specific entity names
- Prefers triples that contain entities from the entity list

## How They Work Together

1. **NER** extracts entities from a text chunk
2. **Standardization** normalizes entity names
3. **Triple Extraction** finds relationships between the standardized entities

## Customizing Prompts

### Option 1: Create Custom Prompts in Your Project

You can create custom prompts in your project directory:

1. Create a `prompt` directory in your `builder` folder:
   ```
   crime_and_punishment/builder/prompt/
   ```

2. Create `__init__.py`:
   ```python
   # Copyright 2023 OpenSPG Authors
   ```

3. Create your custom prompt file (e.g., `crime_ner.py`):
   ```python
   from kag.interface import PromptABC
   
   @PromptABC.register("crime_ner")
   class CrimeNERPrompt(PromptABC):
       template_en = """
       Your custom prompt here...
       """
       
       template_zh = """
       Your Chinese prompt here...
       """
   ```

4. Update `kag_config.yaml`:
   ```yaml
   extractor:
     ner_prompt:
       type: crime_ner  # Your custom prompt
   ```

### Option 2: Modify Default Prompts (Not Recommended)

You could modify the files in `KAG/kag/builder/prompt/default/`, but this is **not recommended** because:
- Changes will be lost if you update KAG
- May break other projects
- Harder to maintain

### Option 3: Use Domain-Specific Prompts

KAG includes domain-specific prompts in `KAG/kag/builder/prompt/medical/` for medical domains. You can create similar domain-specific prompts for literature/novels.

## Example: Custom Prompt for Crime and Punishment

If you want to create a prompt specifically optimized for extracting information from novels:

```python
# crime_and_punishment/builder/prompt/crime_ner.py
from kag.interface import PromptABC
from knext.schema.client import SchemaClient
from knext.schema.model.base import SpgTypeEnum
import json
from string import Template
from typing import List

@PromptABC.register("crime_ner")
class CrimeAndPunishmentNERPrompt(PromptABC):
    template_en = """
    {
    "instruction": "You are extracting entities from Fyodor Dostoevsky's novel 'Crime and Punishment'. Pay special attention to Russian character names (Raskolnikov, Sonya, Porfiry, etc.), locations in St. Petersburg, philosophical concepts, and key events. Extract all important entities with their types, categories, and descriptions.",
    "schema": $schema,
    "input": "$input"
    }
    """
    
    def __init__(self, language: str = "", **kwargs):
        super().__init__(language, **kwargs)
        project_schema = SchemaClient(
            host_addr=self.kag_project_config.host_addr,
            project_id=self.kag_project_config.project_id,
        ).load()
        self.schema = []
        for name, value in project_schema.items():
            if value.spg_type_enum != SpgTypeEnum.Index:
                self.schema.append(name)
        
        self.template = Template(self.template).safe_substitute(
            schema=json.dumps(self.schema)
        )
    
    @property
    def template_variables(self) -> List[str]:
        return ["input"]
```

## Current Configuration

In your `kag_config.yaml`, the prompts are configured as:

```yaml
extractor:
  type: schema_free_extractor
  llm: *openie_llm
  ner_prompt:
    type: default_ner  # Uses KAG/kag/builder/prompt/default/ner.py
  std_prompt:
    type: default_std  # Uses KAG/kag/builder/prompt/default/std.py
  triple_prompt:
    type: default_triple  # Uses KAG/kag/builder/prompt/default/triple.py
```

## Language Support

All prompts support both English (`template_en`) and Chinese (`template_zh`). The language is automatically selected based on your `kag_config.yaml` setting:

```yaml
project:
  language: en  # Uses template_en
  # or
  language: zh  # Uses template_zh
```

Since you have `language: en`, the English templates will be used.

## Viewing the Actual Prompts

To see the full prompt templates:

1. **NER Prompt**: `KAG/kag/builder/prompt/default/ner.py`
2. **Standardization Prompt**: `KAG/kag/builder/prompt/default/std.py`
3. **Triple Prompt**: `KAG/kag/builder/prompt/default/triple.py`

Each file contains:
- `template_en`: English version of the prompt
- `template_zh`: Chinese version of the prompt
- `parse_response()`: Method to parse LLM responses
- `template_variables`: Variables that get substituted in the prompt

## Tips for Crime and Punishment

The default prompts should work well for your novel, but you might want to customize them to:

1. **Better handle Russian names**: Add instructions about Russian naming conventions
2. **Focus on literary elements**: Emphasize extraction of quotes, thoughts, symbols
3. **Improve character relationships**: Better extraction of complex character interactions
4. **Philosophical concepts**: Better recognition of abstract concepts discussed in the novel

## Next Steps

1. **Test with defaults first**: The default prompts should work reasonably well
2. **Review extraction results**: Check what entities and relationships are extracted
3. **Customize if needed**: Create custom prompts if you need better extraction for specific aspects
4. **Iterate**: Refine prompts based on actual extraction quality


