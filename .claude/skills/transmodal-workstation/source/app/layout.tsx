import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import { Sidebar } from "./components/Sidebar";

const geistSans = Geist({ variable: "--font-geist-sans", subsets: ["latin"] });
const geistMono = Geist_Mono({ variable: "--font-geist-mono", subsets: ["latin"] });

// Title shown in the browser tab. Personalize this per workspace.
const TITLE = process.env.NEXT_PUBLIC_TITLE ?? "Transmodal Workstation";

export const metadata: Metadata = {
  title: TITLE,
  description:
    "Local web chat front-end for Claude Code. Wraps the `claude` CLI so any team member gets a Claudian-like UI in the browser, with full tool access to their vault.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="zh-CN" className={`${geistSans.variable} ${geistMono.variable} antialiased`}>
      <body>
        {/* Hub shell: persistent left rail + the active view (chat or skill page).
            The rail links out to sibling local apps; the main pane is the chat. */}
        <div className="flex h-screen overflow-hidden">
          <Sidebar />
          <main className="flex-1 min-w-0 h-screen overflow-hidden">{children}</main>
        </div>
      </body>
    </html>
  );
}
