// Tiny Checkers Engine - make.fun Competition Submission CLI
// Competition: tiny-checkers-01-run-20261201

import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
let competition = '', repoUrl = '', commit = '', title = '', bundle = '', keypair = '';

for (let i = 0; i < args.length; i++) {
  if (args[i] === '--competition' && args[i + 1]) competition = args[++i];
  else if (args[i] === '--repo-url' && args[i + 1]) repoUrl = args[++i];
  else if (args[i] === '--commit' && args[i + 1]) commit = args[++i];
  else if (args[i] === '--title' && args[i + 1]) title = args[++i];
  else if (args[i] === '--bundle' && args[i + 1]) bundle = args[++i];
  else if (args[i] === '--keypair' && args[i + 1]) keypair = args[++i];
}

if (!competition || !repoUrl || !commit || !title || !bundle || !keypair) {
  console.error('Usage: node cli/makefun.mjs submit --competition <name> --repo-url <url> --commit <sha> --title "<title>" --bundle <tar.gz> --keypair <path>');
  process.exit(1);
}

const enginePath = path.join(process.cwd(), 'engine.py');
if (!fs.existsSync(enginePath)) {
  console.error('Error: engine.py not found');
  process.exit(1);
}

const engineSize = fs.statSync(enginePath).size;
console.log(`engine.py size: ${engineSize} bytes (limit: 4096)`);

if (engineSize > 4096) {
  console.error('Error: engine.py exceeds 4096 byte limit');
  process.exit(1);
}

const dossierPath = path.join(process.cwd(), 'dossier.json');
if (fs.existsSync(dossierPath)) {
  const dossier = JSON.parse(fs.readFileSync(dossierPath, 'utf-8'));
  console.log(`dossier.json validated: ${dossier.title}`);
}

const bundlePath = path.resolve(bundle);
if (!fs.existsSync(bundlePath)) {
  console.error(`Error: Bundle file not found: ${bundlePath}`);
  process.exit(1);
}

const keypairPath = path.resolve(keypair);
if (!fs.existsSync(keypairPath)) {
  console.error(`Error: Keypair file not found: ${keypairPath}`);
  process.exit(1);
}

console.log('\n=== Submission Validation Summary ===');
console.log(`Competition: ${competition}`);
console.log(`Repository: ${repoUrl}`);
console.log(`Commit: ${commit}`);
console.log(`Title: ${title}`);
console.log(`Bundle: ${bundlePath}`);
console.log(`Keypair: ${keypairPath}`);
console.log(`engine.py: ${engineSize} bytes (under 4096 limit)`);

console.log('\n✅ All validations passed! Ready for submission.');
console.log(`\nThe GitHub repo ${repoUrl} must be publicly accessible.`);