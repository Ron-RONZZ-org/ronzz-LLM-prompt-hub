/**
 * Pure helpers for send_to_user title matching, revision numbering and the
 * markdown preview table. Kept separate from index.ts so the rules are
 * testable without the opencode plugin runtime.
 */

export interface PreviewRow {
	title: string
	url: string
	revision: string
	revisionNote: string
	path: string
	time: string
}

export interface TitleRecord {
	title: string
	major: number
	minor: number
	order: number
	latest: PreviewRow
}

export interface PreviewState {
	titles: Record<string, TitleRecord>
	nextOrder: number
}

export interface Revision {
	major: number
	minor: number
	revision: string
}

const FUZZY_THRESHOLD = 0.85
const FUZZY_MIN_LENGTH = 4
const FILE_EXTENSION = /\.[a-z0-9]{1,8}$/u

export function normalizeTitle(value: string): string {
	return value.normalize("NFKC").trim().replace(/\s+/g, " ").toLowerCase()
}

/** Title stem for fuzzy comparison: file extensions are ignored on both sides. */
export function fuzzyStem(title: string): string {
	return normalizeTitle(title).replace(FILE_EXTENSION, "").trim()
}

export function levenshtein(a: string, b: string): number {
	if (a === b) return 0
	if (!a.length) return b.length
	if (!b.length) return a.length
	let previous = Array.from({ length: b.length + 1 }, (_, i) => i)
	for (let i = 1; i <= a.length; i++) {
		const current = [i]
		for (let j = 1; j <= b.length; j++) {
			const cost = a[i - 1] === b[j - 1] ? 0 : 1
			current[j] = Math.min(current[j - 1] + 1, previous[j] + 1, previous[j - 1] + cost)
		}
		previous = current
	}
	return previous[b.length]
}

export function titleSimilarity(a: string, b: string): number {
	const left = fuzzyStem(a)
	const right = fuzzyStem(b)
	const longest = Math.max(left.length, right.length)
	if (!longest) return 0
	return 1 - levenshtein(left, right) / longest
}

export function findSimilarTitle(
	title: string,
	records: TitleRecord[],
	threshold = FUZZY_THRESHOLD,
): TitleRecord | null {
	const left = fuzzyStem(title)
	let best: { record: TitleRecord; similarity: number } | null = null
	for (const record of records) {
		const right = fuzzyStem(record.title)
		if (Math.min(left.length, right.length) < FUZZY_MIN_LENGTH) continue
		const similarity = titleSimilarity(title, record.title)
		if (similarity >= threshold && (!best || similarity > best.similarity)) {
			best = { record, similarity }
		}
	}
	return best ? best.record : null
}

export function nextRevision(existing: TitleRecord | undefined, revisionType?: string): Revision {
	if (!existing) return { major: 1, minor: 0, revision: "1.0" }
	if (revisionType === "major") return { major: existing.major + 1, minor: 0, revision: `${existing.major + 1}.0` }
	return {
		major: existing.major,
		minor: existing.minor + 1,
		revision: `${existing.major}.${existing.minor + 1}`,
	}
}

export function emptyState(): PreviewState {
	return { titles: {}, nextOrder: 0 }
}

function markdownCell(value: string): string {
	return value.replace(/\\/g, "\\\\").replace(/\|/g, "\\|").replace(/[\r\n]+/g, " ").trim()
}

export function renderPreviewTable(rows: PreviewRow[]): string {
	const lines = [
		"| Title | URL | Revision number | Revision note |",
		"| --- | --- | --- | --- |",
	]
	for (const row of rows) {
		lines.push(
			`| ${markdownCell(row.title)} | ${row.url} | ${markdownCell(row.revision)} | ${markdownCell(row.revisionNote)} |`,
		)
	}
	return lines.join("\n")
}

/** Latest row per title, in the order titles were first registered. */
export function latestRows(state: PreviewState): PreviewRow[] {
	return Object.values(state.titles)
		.sort((a, b) => a.order - b.order)
		.map((record) => record.latest)
}
