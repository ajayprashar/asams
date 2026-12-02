import cloudflare from "@astrojs/cloudflare";
import react from "@astrojs/react";
import { d1, r2 } from "@emdash-cms/cloudflare";
import { defineConfig } from "astro/config";
import emdash from "emdash/astro";
import { resendEmail } from "emdash-resend";

const siteUrl =
	process.env.EMDASH_SITE_URL ||
	process.env.SITE_URL ||
	"https://asams.aprashar.workers.dev";

const plugins = [];

// Invite-only auth: magic links + invite email via Resend. No OAuth providers.
// RESEND_API_KEY must be present at *build* time (plugin is bundled then) and as a
// Worker secret. A deploy without the build env drops email entirely.
if (process.env.RESEND_API_KEY) {
	plugins.push(
		resendEmail({
			apiKey: process.env.RESEND_API_KEY,
			from: {
				// Verified sending domain: talleyroad.org (Resend + Cloudflare DNS)
				email: process.env.RESEND_FROM_EMAIL || "noreply@talleyroad.org",
				name: process.env.RESEND_FROM_NAME || "ASAMS",
			},
			replyTo: process.env.RESEND_REPLY_TO || "ajay@aprashar.com",
		}),
	);
} else if (process.env.CF_PAGES || process.env.CI || process.argv.includes("build")) {
	console.warn(
		"[asams] RESEND_API_KEY missing at build — emdash-resend will NOT be bundled; magic links will fail until redeployed with the key in the shell.",
	);
}

export default defineConfig({
	output: "server",
	adapter: cloudflare(),
	image: {
		layout: "constrained",
		responsiveStyles: true,
	},
	integrations: [
		react(),
		emdash({
			siteUrl,
			database: d1({ binding: "DB", session: "auto", coalesce: true }),
			storage: r2({ binding: "MEDIA" }),
			authProviders: [],
			plugins,
		}),
	],
	devToolbar: { enabled: false },
});
