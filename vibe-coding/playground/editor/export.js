// Download adapter: package the allowlisted project entries into a ZIP.
import {packageEntries,zip,risk} from './package.js';

export async function downloadProject(project) {
  const entries = packageEntries(project);
  for (const e of entries) {
    const found = risk(e.text) || risk(e.path);
    if (found) throw Error(`Blocked: ${e.path} may contain ${found}. Remove it before exporting.`);
  }
  const blob = zip(entries);
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = (project.name || 'project').replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').toLowerCase() + '.zip';
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 4000);
  return a.download;
}
