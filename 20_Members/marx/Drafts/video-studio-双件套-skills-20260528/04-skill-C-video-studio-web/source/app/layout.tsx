import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";

const geistSans = Geist({ variable: "--font-geist-sans", subsets: ["latin"] });
const geistMono = Geist_Mono({ variable: "--font-geist-mono", subsets: ["latin"] });

const TITLE = process.env.NEXT_PUBLIC_TITLE ?? "Video Studio";

export const metadata: Metadata = {
  title: TITLE,
  description:
    "Local web app for vault-media: Seedance 2.0 + Veo 3.1 + GPT-image-2 image & video generation, with prompt assist, character cards, and a gallery that lives in your Obsidian vault.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="zh-CN" className={`${geistSans.variable} ${geistMono.variable} antialiased`}>
      <body>{children}</body>
    </html>
  );
}
