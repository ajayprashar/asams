/**
 * Member-only document catalog.
 * Local files live under public/members-docs/ when available.
 * Legacy secure-host links remain until PDFs are mirrored.
 */
export type MemberDocument = {
	title: string;
	href: string;
	note: string;
	source: "local" | "legacy";
};

export type MemberDocumentGroup = {
	heading: string;
	items: MemberDocument[];
};

export const memberDocumentGroups: MemberDocumentGroup[] = [
	{
		heading: "Recent minutes & reports",
		items: [
			{
				title: "ASAMS Annual Meeting 2025 — Agenda",
				href: "https://www.asams.org/secure/2025/ASAMS_Annual_Meeting_20250604_Agenda.pdf",
				note: "Legacy secure host",
				source: "legacy",
			},
			{
				title: "ASAMS Annual Meeting 2024 — Minutes (DRAFT)",
				href: "https://www.asams.org/secure/2024/ASAMS_Annual_Meeting_20240506_Minutes_DRAFT.pdf",
				note: "Legacy secure host",
				source: "legacy",
			},
			{
				title: "ASAMS BOG Meeting 2024 — Minutes",
				href: "https://www.asams.org/secure/2024/ASAMS_BOG_Meeting_Minutes_20241105.pdf",
				note: "Legacy secure host",
				source: "legacy",
			},
			{
				title: "ASAMS Membership Report 2024",
				href: "https://www.asams.org/secure/2024/ASAMS_Membership_Report_20241105.pdf",
				note: "Legacy secure host",
				source: "legacy",
			},
		],
	},
	{
		heading: "Earlier years",
		items: [
			{
				title: "ASAMS Annual Meeting 2023 — Minutes",
				href: "https://www.asams.org/secure/2023/ASAMS_Annual_Meeting_2023_Minutes_May_(2023-05-24)v2rd",
				note: "Legacy secure host",
				source: "legacy",
			},
			{
				title: "ASAMS Report to Council 2022",
				href: "https://www.asams.org/secure/2022/ASAMS_Report_to_Council_2022May.pdf",
				note: "Legacy secure host",
				source: "legacy",
			},
			{
				title: "ASAMS BOG Meeting 2021 — Minutes",
				href: "https://www.asams.org/secure/2021/ASAMS_BOG_Meeting_2021_Minutes_2021-09-01.pdf",
				note: "Legacy secure host",
				source: "legacy",
			},
		],
	},
];
