# Brave Search API Client

A simple Python client for the Brave Search API.

## Usage

```python
import asyncio
from brave import Brave, WebSearchParams

client = Brave(api_key="YOUR_API_KEY")    
response = await client.search_web(
    params=WebSearchParams(q="What is Brave Search?")
)
```
