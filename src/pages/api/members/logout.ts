import type { APIRoute } from "astro";

export const prerender = false;

/**
 * Same-origin member sign-out. EmDash's /_emdash/api/auth/logout requires
 * X-EmDash-Request and is awkward from a plain form.
 */
export const POST: APIRoute = async ({ session, request }) => {
	if (session) {
		session.destroy();
	}

	const referer = request.headers.get("referer");
	let location = "/";
	try {
		if (referer) {
			const ref = new URL(referer);
			if (ref.origin === new URL(request.url).origin) {
				location = "/";
			}
		}
	} catch {
		location = "/";
	}

	return new Response(null, {
		status: 302,
		headers: { Location: location },
	});
};
