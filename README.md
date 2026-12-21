# Awesome Language models

Reserve generation space after applying the chat template.

## Decision

Compare counting raw message tokens with counting the serialized conversation including role markers. Subtract the rendered prompt from the context window and cap the requested output. A prompt over budget should fail before sending any paid request.

## Reading path

1. [Render a chat](https://huggingface.co/docs/transformers/main/en/chat_templating)
2. [Measure the token sequence](https://huggingface.co/docs/transformers/main/en/main_classes/tokenizer)
3. [Set generation limits](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def allowance(window, rendered, requested):
    if min(window, rendered, requested) < 0 or rendered > window:
        return None
    return min(window - rendered, requested)

assert allowance(100,91,20) == 9
assert allowance(100,101,5) is None
assert allowance(100,50,5) == 5
```

## Limitations

Synthetic counts only. Provider-specific overhead and hidden tokens can change effective limits. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
