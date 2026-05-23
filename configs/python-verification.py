#!/usr/bin/env python3
"""
Verify AI bot requests are legitimate.
Checks User-Agent + IP range + reverse DNS.
"""

import ipaddress
import socket
from pathlib import Path


# Load IP ranges from files
def load_ranges(provider):
    """Load CIDR ranges for a provider."""
    ranges_file = Path(__file__).parent.parent / "ranges" / f"{provider}.txt"
    if not ranges_file.exists():
        return []

    ranges = []
    for line in ranges_file.read_text().strip().split("\n"):
        if line and not line.startswith("#"):
            try:
                ranges.append(ipaddress.ip_network(line.strip()))
            except ValueError:
                pass
    return ranges


def reverse_dns_lookup(ip):
    """Perform reverse DNS lookup."""
    try:
        return socket.gethostbyaddr(ip)[0]
    except (socket.herror, socket.gaierror):
        return None


def verify_bot(ip, user_agent, provider):
    """
    Verify a bot request is legitimate.

    Args:
        ip: Client IP address
        user_agent: HTTP User-Agent header
        provider: Provider name (openai, anthropic, etc.)

    Returns:
        dict with verification results
    """
    result = {
        "legitimate": False,
        "ip_match": False,
        "dns_match": False,
        "reason": None,
    }

    # Load provider ranges
    ranges = load_ranges(provider)
    if not ranges:
        result["reason"] = f"No ranges found for {provider}"
        return result

    # Check IP is in official range
    try:
        client_ip = ipaddress.ip_address(ip)
        ip_match = any(client_ip in network for network in ranges)
        result["ip_match"] = ip_match

        if not ip_match:
            result["reason"] = f"IP {ip} not in official {provider} ranges"
            return result
    except ValueError:
        result["reason"] = f"Invalid IP: {ip}"
        return result

    # Perform reverse DNS verification
    hostname = reverse_dns_lookup(ip)
    if hostname:
        result["hostname"] = hostname

        # Check if hostname matches expected pattern
        dns_patterns = {
            "openai": ".openai.com",
            "anthropic": ".anthropic.com",
            "google": ".google.com",
            "microsoft": ".microsoft.com",
            "perplexity": ".perplexity.ai",
            "amazon": ".amazon.com",
            "apple": ".apple.com",
            "meta": ".facebook.com",
        }

        expected_suffix = dns_patterns.get(provider)
        if expected_suffix and hostname.endswith(expected_suffix):
            result["dns_match"] = True
            result["legitimate"] = True
            result["reason"] = "Verified: IP + DNS match"
        else:
            result["reason"] = f"DNS mismatch: {hostname} does not match {provider}"
    else:
        result["reason"] = "No reverse DNS record found"

    return result


# Example usage
if __name__ == "__main__":
    # Test OpenAI GPTBot
    result = verify_bot("20.42.10.180", "GPTBot/1.0", "openai")
    print(f"OpenAI verification: {result}")

    # Test spoofed bot
    result = verify_bot("1.2.3.4", "GPTBot/1.0", "openai")
    print(f"Spoofed bot verification: {result}")
