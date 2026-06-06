# greet

A tiny Python utility that builds friendly greeting messages.

## Usage

```python
from greet import greet

print(greet("World"))   # Hello, World!
print(greet("Ada", excited=True))   # Hello, Ada!!!
```

## Running the script

```bash
python greet.py Ada
```

## Development

Run the tests with:

```bash
python -m pytest
```
