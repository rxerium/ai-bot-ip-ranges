#!/usr/bin/env python3
"""
Fetch AI bot IP ranges from official JSON endpoints.
Generates per-provider txt files and aggregated data.
"""

import json
import requests
import sys
from datetime import datetime
from pathlib import Path

# Official JSON endpoints
ENDPOINTS = {
    "openai": {
        "GPTBot": "https://openai.com/gptbot.json",
        "ChatGPT-User": "https://openai.com/chatgpt-user.json",
    },
    "anthropic": {
        "ClaudeBot": "https://claude.com/crawling/bots.json",
    },
    "perplexity": {
        "PerplexityBot": "https://perplexity.ai/perplexitybot.json",
        "Perplexity-User": "https://perplexity.ai/perplexity-user.json",
    },
    "google": {
        "Googlebot": "https://developers.google.com/static/search/apis/ipranges/googlebot.json",
        "Google-Special-Crawlers": "https://developers.google.com/static/search/apis/ipranges/special-crawlers.json",
        "Google-User-Triggered": "https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers.json",
    },
    "microsoft": {
        "Bingbot": "https://www.bing.com/toolbox/bingbot.json",
    },
}


def fetch_json(url):
    """Fetch JSON from URL with error handling."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch {url}: {e}", file=sys.stderr)
        return None


def extract_prefixes(data):
    """Extract CIDR prefixes from JSON data."""
    prefixes = []

    if "prefixes" in data:
        for entry in data["prefixes"]:
            if "ipv4Prefix" in entry:
                prefixes.append(entry["ipv4Prefix"])
            if "ipv6Prefix" in entry:
                prefixes.append(entry["ipv6Prefix"])

    return sorted(set(prefixes))


def main():
    """Main execution."""
    print("🤖 Fetching AI bot IP ranges...\n")

    ranges_dir = Path("ranges")
    data_dir = Path("data")
    ranges_dir.mkdir(exist_ok=True)
    data_dir.mkdir(exist_ok=True)

    all_data = {"last_updated": datetime.utcnow().isoformat() + "Z", "providers": {}}

    changes_detected = False

    for provider, bots in ENDPOINTS.items():
        print(f"📡 {provider.upper()}")
        provider_prefixes = []
        provider_data = {}

        for bot_name, url in bots.items():
            print(f"  → Fetching {bot_name}...", end=" ")
            data = fetch_json(url)

            if data:
                prefixes = extract_prefixes(data)
                provider_prefixes.extend(prefixes)
                provider_data[bot_name] = {
                    "url": url,
                    "creation_time": data.get("creationTime", "unknown"),
                    "prefix_count": len(prefixes),
                    "prefixes": prefixes,
                }
                print(f"✅ {len(prefixes)} ranges")
            else:
                print("❌ Failed")

        # Remove duplicates and sort
        provider_prefixes = sorted(set(provider_prefixes))

        # Write per-provider txt file
        txt_file = ranges_dir / f"{provider}.txt"
        old_content = txt_file.read_text() if txt_file.exists() else ""
        new_content = "\n".join(provider_prefixes) + "\n"

        if old_content != new_content:
            changes_detected = True
            txt_file.write_text(new_content)
            print(f"  💾 Written {len(provider_prefixes)} ranges to {txt_file}")
        else:
            print(f"  ✓ No changes for {provider}")

        all_data["providers"][provider] = provider_data
        print()

    # Write aggregated JSON
    json_file = data_dir / "all_ranges.json"
    json_file.write_text(json.dumps(all_data, indent=2))

    # Write aggregated txt (all ranges)
    all_prefixes = []
    for provider_data in all_data["providers"].values():
        for bot_data in provider_data.values():
            all_prefixes.extend(bot_data["prefixes"])

    all_prefixes = sorted(set(all_prefixes))
    all_txt = ranges_dir / "all.txt"
    all_txt.write_text("\n".join(all_prefixes) + "\n")

    print(f"📊 Summary:")
    print(f"  • Total unique ranges: {len(all_prefixes)}")
    print(f"  • Providers tracked: {len(ENDPOINTS)}")
    print(f"  • Changes detected: {'Yes' if changes_detected else 'No'}")

    # Exit code for GitHub Actions (1 = changes, 0 = no changes)
    sys.exit(1 if changes_detected else 0)


if __name__ == "__main__":
    main()
