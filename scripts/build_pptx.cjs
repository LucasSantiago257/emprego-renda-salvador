const fs = require('fs');
const path = require('path');
const PptxGenJS = require('pptxgenjs');

const ROOT = path.resolve(__dirname, '..');
const SLIDES_MD = path.join(ROOT, 'slides.md');
const IMG_DIR = path.join(ROOT, '_pptx_slides');
const OUT_FILE = path.join(ROOT, 'Emprego_e_Renda_Salvador.pptx');

function extractNotesPerSlide(mdPath) {
  const raw = fs.readFileSync(mdPath, 'utf8').replace(/\r\n/g, '\n');
  // Remove leading frontmatter (slide 1 frontmatter)
  const stripped = raw.replace(/^---\n[\s\S]*?\n---\n/, '');
  // Split on slide separator `---` on its own line (ignore frontmatter blocks like `layout: end`)
  const parts = stripped.split(/\n---\n/);
  const slides = [];
  for (let i = 0; i < parts.length; i++) {
    const part = parts[i].trim();
    // Slidev per-slide frontmatter like `layout: end` sits between two `---`
    if (/^layout:\s*\w+$/m.test(part) && part.split('\n').length <= 4) {
      continue;
    }
    slides.push(part);
  }
  return slides.map((chunk) => {
    const matches = [...chunk.matchAll(/<!--([\s\S]*?)-->/g)];
    if (!matches.length) return '';
    return matches[matches.length - 1][1].trim();
  });
}

async function main() {
  const files = fs
    .readdirSync(IMG_DIR)
    .filter((f) => /^\d+\.png$/i.test(f))
    .sort((a, b) => parseInt(a, 10) - parseInt(b, 10));

  if (files.length === 0) {
    throw new Error(`No PNG slides found in ${IMG_DIR}`);
  }

  const notes = extractNotesPerSlide(SLIDES_MD);
  const pptx = new PptxGenJS();
  pptx.layout = 'LAYOUT_16x9';
  pptx.title = 'Emprego e Renda em Salvador (BA) — O Desafio da Juventude';
  pptx.author = 'Equipe A3 Data Analytics — Salvador (BA)';
  pptx.subject = 'Observatório de Emprego e Renda de Salvador (IBGE, CAGED, RAIS, SIMM, SineBahia)';

  files.forEach((file, idx) => {
    const slide = pptx.addSlide();
    slide.addImage({
      path: path.join(IMG_DIR, file),
      x: 0,
      y: 0,
      w: '100%',
      h: '100%',
    });
    if (notes[idx]) {
      slide.addNotes(notes[idx]);
    }
  });

  await pptx.writeFile({ fileName: OUT_FILE });
  const stat = fs.statSync(OUT_FILE);
  console.log(`Generated ${OUT_FILE} (${files.length} slides, ${(stat.size / 1024 / 1024).toFixed(2)} MB)`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
