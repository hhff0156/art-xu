import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";

const geistSans = Geist({ variable: "--font-geist-sans", subsets: ["latin"] });
const geistMono = Geist_Mono({ variable: "--font-geist-mono", subsets: ["latin"] });

const TITLE = process.env.NEXT_PUBLIC_TITLE ?? "Poster Studio";

export const metadata: Metadata = {
  title: TITLE,
  description:
    "Local web app for cinematic movie / TV / story poster generation, built on the Ideogram 7-block prompt schema with a bilingual genre × director-anchor enum. Powered by vault-media MCP (GPT-image-2 + Seedance 2.0).",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="zh-CN" className={`${geistSans.variable} ${geistMono.variable} antialiased`}>
      <body>{children}</body>
    </html>
  );
}
