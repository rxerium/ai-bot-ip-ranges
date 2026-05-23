# AI Bot IP Ranges

[![Update IP Ranges](https://github.com/rxerium/ai-bot-ip-ranges/actions/workflows/update-ranges.yml/badge.svg)](https://github.com/rxerium/ai-bot-ip-ranges/actions/workflows/update-ranges.yml)

A collection of official IP ranges for AI bot crawlers from major providers.

## Overview

This repository tracks and aggregates IP address ranges published by AI providers for their web crawlers. These ranges are useful for:

- ✅ Verifying legitimate bot traffic
- 🛡️ Configuring firewall rules
- 📊 Analytics filtering
- 🚫 Selective bot blocking
- 🔍 Security monitoring

**Last updated:** `2026-05-23T09:01:28.896616Z`

## Quick Start

### Download Ranges

```bash
# All providers combined
curl -O https://raw.githubusercontent.com/rxerium/ai-bot-ip-ranges/main/ranges/all.txt

# Specific provider
curl -O https://raw.githubusercontent.com/rxerium/ai-bot-ip-ranges/main/ranges/openai.txt
```

### Available Files

| Provider | File | Range Count |
|----------|------|-------------|
| Anthropic | [`ranges/anthropic.txt`](ranges/anthropic.txt) | 20 |
| Google | [`ranges/google.txt`](ranges/google.txt) | 1625 |
| Microsoft | [`ranges/microsoft.txt`](ranges/microsoft.txt) | 28 |
| Openai | [`ranges/openai.txt`](ranges/openai.txt) | 268 |
| Perplexity | [`ranges/perplexity.txt`](ranges/perplexity.txt) | 12 |
| **All** | [`ranges/all.txt`](ranges/all.txt) | **1953** |

## IP Ranges by Provider


### Anthropic

**Total ranges:** 20

<details>
<summary>View Anthropic IP ranges</summary>

#### ClaudeBot

- **Source:** [https://claude.com/crawling/bots.json](https://claude.com/crawling/bots.json)
- **Last updated:** `2026-05-01T20:46:04Z`
- **Range count:** 20

```
136.107.176.208/32
216.73.216.0/22
34.11.34.31/32
34.150.241.79/32
34.162.191.81/32
34.162.230.222/32
34.162.244.71/32
34.182.140.95/32
34.182.161.143/32
34.182.218.27/32
... and 10 more
```

**📄 Full list:** [`ranges/anthropic.txt`](ranges/anthropic.txt)

</details>

### Google

**Total ranges:** 1625

<details>
<summary>View Google IP ranges</summary>

#### Googlebot

- **Source:** [https://developers.google.com/static/search/apis/ipranges/googlebot.json](https://developers.google.com/static/search/apis/ipranges/googlebot.json)
- **Last updated:** `2026-05-22T14:46:16.000000`
- **Range count:** 311

```
192.178.4.0/27
192.178.4.128/27
192.178.4.160/27
192.178.4.192/27
192.178.4.224/27
192.178.4.32/27
192.178.4.64/27
192.178.4.96/27
192.178.5.0/27
192.178.6.0/27
... and 301 more
```

#### Google-Special-Crawlers

- **Source:** [https://developers.google.com/static/search/apis/ipranges/special-crawlers.json](https://developers.google.com/static/search/apis/ipranges/special-crawlers.json)
- **Last updated:** `2026-05-22T14:46:20.000000`
- **Range count:** 266

```
108.177.2.0/27
108.177.2.128/27
108.177.2.160/27
108.177.2.192/27
108.177.2.224/27
108.177.2.32/27
108.177.2.64/27
108.177.2.96/27
192.178.16.0/27
192.178.16.128/27
... and 256 more
```

#### Google-User-Triggered

- **Source:** [https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers.json](https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers.json)
- **Last updated:** `2026-05-22T14:46:17.000000`
- **Range count:** 1048

```
107.178.192.0/27
107.178.192.128/27
107.178.192.160/27
107.178.192.192/27
107.178.192.224/27
107.178.192.32/27
107.178.192.64/27
107.178.192.96/27
107.178.193.0/27
107.178.193.128/27
... and 1038 more
```

**📄 Full list:** [`ranges/google.txt`](ranges/google.txt)

</details>

### Microsoft

**Total ranges:** 28

<details>
<summary>View Microsoft IP ranges</summary>

#### Bingbot

- **Source:** [https://www.bing.com/toolbox/bingbot.json](https://www.bing.com/toolbox/bingbot.json)
- **Last updated:** `2024-01-03T10:00:00.121331`
- **Range count:** 28

```
13.66.139.0/24
13.66.144.0/24
13.67.10.16/28
13.69.66.240/28
13.71.172.224/28
139.217.52.0/28
157.55.39.0/24
191.233.204.224/28
199.30.24.0/23
20.125.163.80/28
... and 18 more
```

**📄 Full list:** [`ranges/microsoft.txt`](ranges/microsoft.txt)

</details>

### Openai

**Total ranges:** 268

<details>
<summary>View Openai IP ranges</summary>

#### GPTBot

- **Source:** [https://openai.com/gptbot.json](https://openai.com/gptbot.json)
- **Last updated:** `2025-10-30T11:00:00.000000`
- **Range count:** 21

```
132.196.86.0/24
172.182.202.0/25
172.182.204.0/24
172.182.207.0/25
172.182.214.0/24
172.182.215.0/24
20.125.66.80/28
20.171.206.0/24
20.171.207.0/24
4.227.36.0/25
... and 11 more
```

#### ChatGPT-User

- **Source:** [https://openai.com/chatgpt-user.json](https://openai.com/chatgpt-user.json)
- **Last updated:** `2026-05-21T03:03:10.233980`
- **Range count:** 247

```
104.210.139.192/28
104.210.139.224/28
13.65.138.112/28
13.65.138.96/28
13.67.72.16/28
13.70.107.160/28
13.71.2.208/28
13.76.115.224/28
13.76.115.240/28
13.76.116.80/28
... and 237 more
```

**📄 Full list:** [`ranges/openai.txt`](ranges/openai.txt)

</details>

### Perplexity

**Total ranges:** 12

<details>
<summary>View Perplexity IP ranges</summary>

#### PerplexityBot

- **Source:** [https://perplexity.ai/perplexitybot.json](https://perplexity.ai/perplexitybot.json)
- **Last updated:** `2025-02-07T16:56:00.000000`
- **Range count:** 8

```
107.20.236.150/32
18.210.92.235/32
18.97.1.228/30
18.97.9.96/29
3.211.124.183/32
3.222.232.239/32
3.224.62.45/32
3.231.139.107/32```

#### Perplexity-User

- **Source:** [https://perplexity.ai/perplexity-user.json](https://perplexity.ai/perplexity-user.json)
- **Last updated:** `2025-10-17T10:17:00.000000`
- **Range count:** 4

```
18.97.21.0/30
18.97.43.80/29
34.193.163.52/32
44.208.221.197/32```

**📄 Full list:** [`ranges/perplexity.txt`](ranges/perplexity.txt)

</details>

## Summary

- **Total unique ranges:** 1953
- **Providers tracked:** 5
- **Update frequency:** Weekly (every Monday)

## Usage Examples

### Nginx

```nginx
# Allow OpenAI bots
include /path/to/openai.txt;
allow all;
```

### Apache

```apache
# Block all AI bots
Include /path/to/all.txt
Deny from all
```

### Python

```python
import ipaddress

def is_ai_bot(ip_address):
    with open('ranges/all.txt') as f:
        for line in f:
            network = ipaddress.ip_network(line.strip())
            if ipaddress.ip_address(ip_address) in network:
                return True
    return False
```

## Verification

**Important:** IP ranges alone are not sufficient for bot verification. Always combine with:

1. **User-Agent header** - Check the bot identifies correctly
2. **Reverse DNS** - Verify rDNS matches provider's domain
3. **IP range** - Confirm IP is in published ranges

User-Agent headers can be spoofed easily, so multi-factor verification is recommended.

## Data Sources

All IP ranges are fetched directly from official provider endpoints. See [`fetch_ranges.py`](fetch_ranges.py) for the complete list of sources.

## Updates

- Automatically updated every **Monday at 00:00 UTC**
- Changes are committed only when ranges actually update
- Manual updates can be triggered via [Actions](https://github.com/rxerium/ai-bot-ip-ranges/actions)

## Contributing

Found a new AI bot with published IP ranges? Open an issue or PR with:

- Provider name
- Official JSON endpoint URL
- Bot purpose (training/indexing/user-triggered)

## License

MIT License - see [LICENSE](LICENSE)

## Related Resources

- [robots.txt for AI](https://ai.robots.txt/)
- [Project Discovery - Web Crawlers](https://github.com/projectdiscovery/nuclei-templates)
- [IANA IP Allocations](https://www.iana.org/assignments/ipv4-address-space/)

---

**Maintained by [@rxerium](https://github.com/rxerium)** • [rxerium.com](https://rxerium.com)
