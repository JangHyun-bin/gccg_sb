export interface LinkEntry {
  slug: string;
  related: string[];
  prev?: string | null;
  next?: string | null;
}

export interface LinkError {
  source: string;
  kind: 'prev' | 'next' | 'related';
  target: string;
}

export function checkLinks(entries: LinkEntry[]): LinkError[] {
  const slugs = new Set(entries.map((e) => e.slug));
  const errors: LinkError[] = [];

  // Strip optional relative path prefix (e.g., "../dir/") and .md suffix,
  // leaving the basename to match against slugs.
  const resolve = (v: string) => {
    const basename = v.split(/[\\/]/).pop() ?? v;
    return basename.replace(/\.md$/, '');
  };

  for (const e of entries) {
    if (e.prev && !slugs.has(resolve(e.prev))) {
      errors.push({ source: e.slug, kind: 'prev', target: e.prev });
    }
    if (e.next && !slugs.has(resolve(e.next))) {
      errors.push({ source: e.slug, kind: 'next', target: e.next });
    }
    for (const r of e.related) {
      if (!slugs.has(resolve(r))) {
        errors.push({ source: e.slug, kind: 'related', target: r });
      }
    }
  }
  return errors;
}
