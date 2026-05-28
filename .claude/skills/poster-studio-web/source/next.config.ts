import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Allow external COS image domains (vault-media returns trbucket-….cos.ap-shanghai.myqcloud.com URLs)
  images: {
    remotePatterns: [
      { protocol: "https", hostname: "trbucket-1419823200.cos.ap-shanghai.myqcloud.com" },
      { protocol: "https", hostname: "*.myqcloud.com" },
    ],
  },
};

export default nextConfig;
