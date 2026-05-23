// Cloudflare Worker to block AI bot crawlers
// Deploy this as a Cloudflare Worker

// AI bot User-Agent patterns
const AI_BOT_PATTERNS = [
  /GPTBot/i,
  /ChatGPT-User/i,
  /ClaudeBot/i,
  /Claude-User/i,
  /Claude-SearchBot/i,
  /Google-Agent/i,
  /PerplexityBot/i,
  /Perplexity-User/i,
  /Amazonbot/i,
  /Amzn-SearchBot/i,
  /Amzn-User/i,
  /Applebot/i,
  /CCBot/i,
  /DuckAssistBot/i,
  /meta-externalagent/i,
  /meta-webindexer/i,
  /meta-externalfetcher/i,
  /MistralAI-Index/i,
  /MistralAI-User/i,
];

// Official IP ranges (update from ranges/*.txt)
const OFFICIAL_RANGES = {
  openai: [
    '20.42.10.176/28',
    '172.203.190.128/27',
    // Add more ranges from ranges/openai.txt
  ],
  anthropic: [
    '160.79.104.0/23',
    // Add more ranges from ranges/anthropic.txt
  ],
  // Add other providers
};

// Check if IP is in CIDR range
function ipInRange(ip, cidr) {
  const [range, bits = 32] = cidr.split('/');
  const mask = ~(2 ** (32 - bits) - 1);
  return (ip2int(ip) & mask) === (ip2int(range) & mask);
}

function ip2int(ip) {
  return ip.split('.').reduce((int, oct) => (int << 8) + parseInt(oct, 10), 0) >>> 0;
}

// Main worker
export default {
  async fetch(request) {
    const userAgent = request.headers.get('user-agent') || '';
    const clientIP = request.headers.get('cf-connecting-ip');
    
    // Check if User-Agent matches AI bot pattern
    const isAIBot = AI_BOT_PATTERNS.some(pattern => pattern.test(userAgent));
    
    if (isAIBot) {
      // Verify IP is from official range
      let isOfficialIP = false;
      
      for (const [provider, ranges] of Object.entries(OFFICIAL_RANGES)) {
        if (ranges.some(range => ipInRange(clientIP, range))) {
          isOfficialIP = true;
          break;
        }
      }
      
      // Block if User-Agent matches but IP is not official (spoofed bot)
      if (!isOfficialIP) {
        return new Response('Forbidden: Spoofed AI bot User-Agent detected', {
          status: 403,
          headers: {
            'content-type': 'text/plain',
          },
        });
      }
    }
    
    // Allow legitimate traffic
    return fetch(request);
  },
};
