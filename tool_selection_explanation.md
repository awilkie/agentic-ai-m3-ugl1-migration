# How LLMs Decide Which Tool to Use

The LLM decides which tool to use primarily based on the **function name** and its **docstring description**.

In the codebase (`M3_UGL_1.py`), this happens in two ways:

### 1. Automatic Detection (The Magic Way)
The `aisuite` library inspects your Python function and extracts the docstring to tell the LLM what the tool does.

Look at the `get_current_time` function:

```python
def get_current_time():
    """
    Returns the current time as a string.
    """
    return datetime.now().strftime("%H:%M:%S")
```

When you pass `tools=[get_current_time]`, `aisuite` automatically reads that docstring (`"Returns the current time as a string."`). The LLM sees this description and matches it against your prompt `"What time is it?"` to decide "Aha! This tool helps me answer the user."

### 2. Manual Definition (The Explicit Way)
The code also demonstrates how to manually define the schema, which shows exactly what the LLM sees behind the scenes:

```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_current_time", 
        "description": "Returns the current time as a string.", # <--- THIS is what the LLM reads
        "parameters": {}
    }
}]
```

**The Decision Process:**
1. **Context:** You send the prompt *"What time is it?"*
2. **Tools:** You send a list of available tools with their **descriptions**.
3. **Reasoning:** The LLM analyzes the prompt and sees that it requires time information. It looks at its list of tools, sees `get_current_time` is described as "Returns the current time...", and explicitly selects that tool in its response.
