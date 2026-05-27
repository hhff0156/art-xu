import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Allow long-running video generation tool calls (Seedance can take 180s+)
  experimental: {
    proxyTimeout: 600_000,
  },
};

export default nextConfig;
