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
    "amazon": {
        "Amazonbot": "https://developer.amazon.com/support/amazonbot/ip-addresses.json",
        "Amazonbot-Search": "https://developer.amazon.com/support/amazonbot/searchbot-ip-addresses.json",
        "Amzn-User": "https://developer.amazon.com/support/amazonbot/live-ip-addresses.json",
    },
    "apple": {
        "Applebot": "https://search.developer.apple.com/applebot.json",
    },
    "commoncrawl": {
        "CCBot": "https://index.commoncrawl.org/ccbot.json",
    },
    "duckduckgo": {
        "DuckAssistBot": "https://duckduckgo.com/duckassistbot.json",
    },
    "meta": {
        "Meta-ExternalAgent": "https://developers.facebook.com/robots/ips.json",
    },
    "mistral": {
        "MistralAI-Index": "https://mistral.ai/mistralai-index-ips.json",
        "MistralAI-User": "https://mistral.ai/mistralai-user-ips.json",
    },
}


def fetch_json(url):
    """Fetch JSON from URL with error handling."""
    try:
        response = requests.get(url, timeout=30)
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
    changelog = []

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
        old_ranges = (
            set(txt_file.read_text().strip().split("\n"))
            if txt_file.exists()
            else set()
        )
        new_ranges = set(provider_prefixes)

        added = new_ranges - old_ranges
        removed = old_ranges - new_ranges

        if added or removed:
            changes_detected = True
            txt_file.write_text("\n".join(provider_prefixes) + "\n")
            print(f"  💾 Written {len(provider_prefixes)} ranges to {txt_file}")

            change_entry = f"**{provider.upper()}**: "
            if added:
                change_entry += f"+{len(added)} ranges"
            if removed:
                if added:
                    change_entry += ", "
                change_entry += f"-{len(removed)} ranges"
            changelog.append(change_entry)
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

    # Write changelog if changes detected
    if changelog:
        changelog_file = Path("CHANGELOG.md")
        today = datetime.utcnow().strftime("%Y-%m-%d")

        # Read existing changelog or create header
        if changelog_file.exists():
            existing = changelog_file.read_text()
        else:
            existing = "# Changelog\n\nAll notable changes to AI bot IP ranges.\n\n"

        # Prepend new entry
        new_entry = f"## {today}\n\n" + "\n".join(f"- {c}" for c in changelog) + "\n\n"
        changelog_file.write_text(
            existing.replace(
                "# Changelog\n\nAll notable changes to AI bot IP ranges.\n\n",
                f"# Changelog\n\nAll notable changes to AI bot IP ranges.\n\n{new_entry}",
            )
        )
        print(f"\n📝 Updated CHANGELOG.md")

    # Exit code for GitHub Actions (1 = changes, 0 = no changes)
    sys.exit(1 if changes_detected else 0)


if __name__ == "__main__":
    main()
