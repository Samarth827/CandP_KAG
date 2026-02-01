# Troubleshooting: Extractor Issues

## Issue: Extractor Enters and Immediately Leaves Without Extracting

### Possible Causes

1. **Prompts Not Registered**
   - Custom prompts must be imported before the extractor runs
   - Check that `import_modules_from_path(dir_path)` in `indexer.py` is importing the `prompt/` directory

2. **Prompt Registration Failure**
   - If prompts fail to register, the extractor falls back to defaults
   - Default prompts might not work with your custom schema

3. **Empty NER Results**
   - If NER returns empty results, the extractor skips the rest
   - Check LLM API key and model availability

4. **Silent Errors**
   - `with_except=False` in extractor means errors are caught silently
   - Check logs for any error messages

### Solution: Ensure Prompts Are Imported

The `__init__.py` in `builder/prompt/` now explicitly imports the prompt modules:

```python
from . import ner
from . import std
from . import triple
```

This ensures the `@PromptABC.register()` decorators execute when the module is imported.

### Testing Prompt Registration

Add this to your `indexer.py` before `buildKB()`:

```python
from kag.interface import PromptABC

# Test if prompts are registered
try:
    ner_prompt = PromptABC.from_config({"type": "crime_ner"})
    print("✓ crime_ner prompt registered")
except Exception as e:
    print(f"✗ crime_ner prompt NOT registered: {e}")

try:
    std_prompt = PromptABC.from_config({"type": "crime_std"})
    print("✓ crime_std prompt registered")
except Exception as e:
    print(f"✗ crime_std prompt NOT registered: {e}")

try:
    triple_prompt = PromptABC.from_config({"type": "crime_triple"})
    print("✓ crime_triple prompt registered")
except Exception as e:
    print(f"✗ crime_triple prompt NOT registered: {e}")
```

## Schema-Free vs Schema-Constraint Extractor

### Both Use Your Schema!

**Important**: Both extractors load and use your schema. The difference is in how they extract relationships:

### `schema_free_extractor` (Current)
- Uses `triple_prompt` for OpenIE-style extraction
- More flexible - can extract any relationships
- Good for: General text, when you want maximum flexibility
- **Still validates entities against your schema**

### `schema_constraint_extractor` (Alternative)
- Uses `relation_prompt` and `event_prompt` for schema-constrained extraction
- More strict - enforces schema-defined relationships
- Good for: When you want strict adherence to schema relationships
- Requires schema-defined relations

### Recommendation

**For Crime and Punishment**, `schema_free_extractor` is fine because:
1. It still uses your schema to validate entity types
2. It's more flexible for literary text with complex relationships
3. Your custom prompts optimize it for the novel

However, if you want stricter schema enforcement, you can switch to `schema_constraint_extractor` but you'll need to:
1. Create `relation_prompt` and `event_prompt` instead of `triple_prompt`
2. Ensure your schema has all relationships defined

## Debugging Steps

1. **Check Prompt Registration**
   ```python
   # Add to indexer.py
   from kag.interface import PromptABC
   print("Available prompts:", PromptABC.list_all())
   ```

2. **Check LLM Connection**
   - Verify API key is correct
   - Test with a simple LLM call
   - Check if model name is correct for your provider

3. **Check Schema Loading**
   ```python
   from knext.schema.client import SchemaClient
   schema = SchemaClient(host_addr="http://127.0.0.1:8887", project_id=1).load()
   print("Schema types:", list(schema.keys()))
   ```

4. **Enable Debug Logging**
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```

5. **Check Chunk Content**
   - Verify text file is being read
   - Check if chunks are being created
   - Ensure chunks have content

## Common Issues

### Issue: "Prompt type 'crime_ner' not found"
**Solution**: Make sure `import_modules_from_path(dir_path)` is called BEFORE building the KB, and that the prompt modules are imported in `__init__.py`

### Issue: Empty extraction results
**Solution**: 
- Check LLM API is working
- Verify model name is correct
- Check if text chunks are too small or empty
- Review prompt template for errors

### Issue: Extractor exits immediately
**Solution**:
- Check if NER is returning empty results
- Verify prompts are registered
- Check for silent exceptions in logs
- Ensure schema is committed to OpenSPG server

