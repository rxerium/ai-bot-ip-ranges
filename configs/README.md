# Configuration Examples

Ready-to-use configuration snippets for blocking or verifying AI bot crawlers.

## Available Configurations

### [nginx-block.conf](nginx-block.conf)
Nginx configuration for blocking AI bots with spoofed User-Agents from unofficial IPs.

**Features:**
- IP range verification using `geo` directive
- User-Agent detection with `map` directive
- Returns 403 for bots claiming official User-Agent from non-official IPs

### [apache-htaccess](apache-htaccess)
Apache `.htaccess` rules for blocking AI bot User-Agents.

**Features:**
- Simple User-Agent blocking via mod_rewrite
- Alternative IP-based blocking via mod_authz_core

### [cloudflare-worker.js](cloudflare-worker.js)
Cloudflare Worker for edge-level bot verification.

**Features:**
- User-Agent pattern matching
- CIDR IP range verification
- Blocks spoofed bots at the edge
- Minimal latency impact

### [python-verification.py](python-verification.py)
Python script for multi-factor bot verification.

**Features:**
- IP range verification
- Reverse DNS lookup
- Provider-specific hostname validation
- Returns detailed verification results

## Usage

1. Choose the configuration that matches your platform
2. Update file paths to point to your local `ranges/` directory
3. Deploy to your environment
4. Test with known bot IPs before production

## Verification Best Practices

Always combine multiple verification methods:

1. **User-Agent check** - Confirm bot identifies correctly
2. **IP range check** - Verify IP is in official published ranges
3. **Reverse DNS** - Validate rDNS hostname matches provider

Single-factor verification (User-Agent only) is insufficient as User-Agent headers are easily spoofed.

## Need Help?

- Open an issue if you need help adapting these configs
- Submit a PR if you have configs for other platforms (HAProxy, Traefik, AWS WAF, etc.)
