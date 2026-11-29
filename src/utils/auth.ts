/** Minimal shape of EmDash `Astro.locals.user` for site gates. */
export interface SiteUser {
	id: string;
	email?: string | null;
	name?: string | null;
	role?: number;
	disabled?: boolean | number | null;
}

export const ROLE = {
	subscriber: 10,
	contributor: 20,
	author: 30,
	editor: 40,
	admin: 50,
} as const;

export function getSiteUser(locals: App.Locals): SiteUser | null {
	const user = locals.user as SiteUser | undefined;
	if (!user?.id) return null;
	if (user.disabled) return null;
	return user;
}

export function isMember(user: SiteUser | null | undefined): boolean {
	return Boolean(user && typeof user.role === "number" && user.role >= ROLE.subscriber);
}

export function displayName(user: SiteUser): string {
	return user.name?.trim() || user.email?.trim() || "Member";
}

/** EmDash admin login; after sign-in, members should open /members. */
export function memberLoginHref(returnTo = "/members"): string {
	const next = encodeURIComponent(returnTo);
	return `/_emdash/admin/login?redirect=${next}`;
}

