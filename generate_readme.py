#!/usr/bin/env python3
"""
Generate README.md with expandable sections for each provider.
"""

import json
from pathlib import Path
from datetime import datetime


def load_data():
    """Load aggregated JSON data."""
    data_file = Path("data/all_ranges.json")
    if not data_file.exists():
        return None
    return json.loads(data_file.read_text())


def count_ranges(provider_data):
    """Count total ranges for a provider."""
    total = 0
    for bot_data in provider_data.values():
        total += bot_data.get("prefix_count", 0)
    return total


def generate_provider_section(provider, provider_data):
    """Generate expandable markdown section for a provider."""
    total_ranges = count_ranges(provider_data)

    section = f"\n### {provider.capitalize()}\n\n"
    section += f"**Total ranges:** {total_ranges}\n\n"
    section += "<details>\n"
    section += f"<summary>View {provider.capitalize()} IP ranges</summary>\n\n"

    for bot_name, bot_data in provider_data.items():
        section += f"#### {bot_name}\n\n"
        section += f"- **Source:** [{bot_data['url']}]({bot_data['url']})\n"
        section += f"- **Last updated:** `{bot_data['creation_time']}`\n"
        section += f"- **Range count:** {bot_data['prefix_count']}\n\n"

        if bot_data["prefixes"]:
            section += "```\n"
            section += "\n".join(bot_data["prefixes"][:10])  # Show first 10
            if len(bot_data["prefixes"]) > 10:
                section += f"\n... and {len(bot_data['prefixes']) - 10} more\n"
            section += "```\n\n"

    section += f"**📄 Full list:** [`ranges/{provider}.txt`](ranges/{provider}.txt)\n\n"
    section += "</details>\n"

    return section


def generate_readme():
    """Generate complete README."""
    data = load_data()

    if not data:
        print("❌ No data found. Run fetch_ranges.py first.")
        return

    readme = """# AI Bot IP Ranges

[![Update IP Ranges](https://github.com/rxerium/ai-bot-ip-ranges/actions/workflows/update-ranges.yml/badge.svg)](https://github.com/rxerium/ai-bot-ip-ranges/actions/workflows/update-ranges.yml)

A collection of official IP ranges for AI bot crawlers from major providers.

## Overview

This repository tracks and aggregates IP address ranges published by AI providers for their web crawlers. These ranges are useful for:

- ✅ Verifying legitimate bot traffic
- 🛡️ Configuring firewall rules
- 📊 Analytics filtering
- 🚫 Selective bot blocking
- 🔍 Security monitoring

**Last updated:** `{last_updated}`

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
{provider_table}| **All** | [`ranges/all.txt`](ranges/all.txt) | **{total_ranges}** |

## IP Ranges by Provider

"""

    # Build provider table
    provider_table_rows = []
    for provider in sorted(data["providers"].keys()):
        count = count_ranges(data["providers"][provider])
        if count > 0:  # Only include providers with ranges
            provider_table_rows.append(
                f"| {provider.capitalize()} | [`ranges/{provider}.txt`](ranges/{provider}.txt) | {count} |"
            )

    total_ranges = sum(count_ranges(p) for p in data["providers"].values())

    readme = readme.format(
        last_updated=data["last_updated"],
        provider_table="\n".join(provider_table_rows) + "\n",
        total_ranges=total_ranges,
    )

    # Add provider sections (only non-empty)
    for provider in sorted(data["providers"].keys()):
        if count_ranges(data["providers"][provider]) > 0:
            readme += generate_provider_section(provider, data["providers"][provider])

    # Add summary statistics
    total_ranges = sum(count_ranges(p) for p in data["providers"].values())

    readme += f"""
## Summary

- **Total unique ranges:** {total_ranges}
- **Providers tracked:** {len(data["providers"])}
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
"""

    # Write README
    readme_file = Path("README.md")
    readme_file.write_text(readme)
    print(f"✅ Generated README.md ({len(readme)} bytes)")


if __name__ == "__main__":
    generate_readme()
