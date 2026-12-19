// Research figure: agreement between two frontier models, a Somali dictionary and four corpora on
// 150 science concepts. Dec 2026. !! VERIFY SOMALI !! (all Somali lines are drafts).
// Data: ../results/science/agreement.json, made by scripts/agreement.py.
//
// Run from this folder: npm install, put Literata-Regular.ttf and Literata-Bold.ttf in fonts/, npm run figure
// Out: fig-science-agreement-en.png and -so.png (1600x2000)

import React from 'react';
import fs from 'fs';
import path from 'path';
import { ImageResponse } from 'next/og';

const FONTS_DIR = process.env.FONTS_DIR ?? path.join(__dirname, 'fonts');
const OUT_DIR = __dirname;
const D = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'results', 'science', 'agreement.json'), 'utf8'));
const BG = '#FFFFFF', TEXT = '#171715', MUTED = '#5F5B54', RULE = '#DAD7D0';
const font = (f: string, weight: 400 | 700) => ({ name: 'Literata', data: fs.readFileSync(path.join(FONTS_DIR, f)), weight, style: 'normal' as const });
const fonts = [font('Literata-Regular.ttf', 400), font('Literata-Bold.ttf', 700)];

const COLS = ['dictionary', 'web', 'somaliweb_v1', 'wikipedia', 'qor', 'opus', 'sonnet'] as const;
const FIELDS = ['medicine', 'maths', 'earth', 'biology', 'physics', 'chemistry'] as const;
const pct = ([x, n]: [number, number]) => Math.round((100 * x) / n);
const a = (row: string) => COLS.map((c) => (D.agreement[row][c] ? pct(D.agreement[row][c]) : null));
const b = (g: string) => COLS.map((c) => (c === 'opus' || c === 'sonnet' ? pct(D.coverage[g][`${c}_dict`]) : Math.round((100 * D.coverage[g][c]) / 25)));

// One hue, light to dark, linear between two ends.
const lo = [0xee, 0xf5, 0xf3], hi = [0x0b, 0x57, 0x4b];
const fill = (v: number) => `rgb(${lo.map((l, i) => Math.round(l + ((hi[i] - l) * v) / 100)).join(',')})`;

// Number colour: whichever of white and ink contrasts more with the cell.
const lum = (c: number[]) => { const [x, y, z] = c.map((v) => { const k = v / 255; return k <= 0.03928 ? k / 12.92 : ((k + 0.055) / 1.055) ** 2.4; }); return 0.2126 * x + 0.7152 * y + 0.0722 * z; };
const onCell = (v: number) => { const L = lum(lo.map((l, i) => l + ((hi[i] - l) * v) / 100)); return 1.05 / (L + 0.05) >= (L + 0.05) / (lum([23, 23, 21]) + 0.05) ? '#FFFFFF' : TEXT; };

const COPY = {
  en: {
    size: 60,
    title: `Opus matched a Somali dictionary on ${pct(D.agreement.opus.dictionary)}% of science answers, Sonnet on ${pct(D.agreement.sonnet.dictionary)}%`,
    sub: '150 science concepts. 2 Claude models, 4 text collections, and Qaamuuska Af-Soomaaliga (2012).',
    col: ['Dictionary', 'FineWeb-2', 'SomaliWeb v1', 'Wikipedia', 'Qor', 'Opus 5.5', 'Sonnet 5.5'],
    kind: ['reference', 'public web', 'our web data', 'public web', 'community', 'AI', 'AI'],
    aTitle: 'When one source gives a term, how often is it also in the others? (%)',
    aRows: [['Opus 5.5', '450 answers'], ['Sonnet 5.5', '450 answers'], ['Dictionary', '135 concepts']],
    bTitle: 'By field', bLeft: 'Concepts with a Somali term (%)', bRight: 'Match dictionary (%)',
    fields: { biology: 'Biology', chemistry: 'Chemistry', physics: 'Physics', maths: 'Maths', earth: 'Earth, space', medicine: 'Medicine' },
    notes: ['Dictionary: Qaamuuska Af-Soomaaliga, edited by Annarita Puglielli and Cabdalla Cumar Mansuur, Roma TrE-Press, 2012.',
      'Each model answered every concept 3 times. Each field has 25 concepts. The dictionary has no word for 15 of the 150 concepts, so 90% is the most a model could match.',
      'A borrowed word in a different spelling counts as no match. Counting those, Opus is 68% and Sonnet 57%.',
      'Text collections: a term counts if its science meaning was seen in up to 10 sampled sentences (6 outside FineWeb-2), so these are minimums. Claude judged the meanings; no native speaker has checked them yet.',
      'SomaliWeb v1 and FineWeb-2 overlap. Qor is consented community writing: 3,629 sentences, not written about science.'],
  },
  so: {
    // Headline by the founder, 19 Dec 2026 (typos in the dictionary's name and "yayay" corrected).
    title: '150 Eray bixino saynis ah ayaynu ka eegnay Qaamuuska Af-Soomaaliga, kadib waxaynu eegnay sida ay isku waafaqeen kayd xogeedyo uu kamid yahay Qor iyo laba model oo ah kuwa hormuudka ah.',
    size: 41,
    sub: `${pct(D.agreement.opus.dictionary)}% ayuu modelka Opus waafaqay qaamuuska, halka Sonnet uu waafaqay ${pct(D.agreement.sonnet.dictionary)}%.`, // founder's wording, 19 Dec 2026
    col: ['Qaamuuska', 'FineWeb-2', 'SomaliWeb v1', 'Wikipedia', 'Qor', 'Opus 5.5', 'Sonnet 5.5'],
    kind: ['tixraac', 'webka', 'webka, Unkad', 'webka', 'bulshada', 'AI', 'AI'],
    aTitle: 'Mid kastaa inta laga helay boqolkiiba, sidoo kalena waxaa loo eegay inta uu ka waafaqay qaamuuska oo ah tixraaca.', // founder's wording, 19 Dec 2026
    aRows: [['Opus 5.5', '450 jawaab'], ['Sonnet 5.5', '450 jawaab'], ['Qaamuuska', '135 eray']],
    bTitle: 'Maaddo', bLeft: 'Inta eray Soomaali ah laga helay (%)', bRight: 'Waafaqay qaamuuska (%)',
    fields: { biology: 'Bayooloji', chemistry: 'Kimistari', physics: 'Fiisikis', maths: 'Xisaab', earth: 'Cir iyo dhul', medicine: 'Caafimaad' },
    notes: ['Tixraac: Qaamuuska Af-Soomaaliga, Annarita Puglielli iyo Cabdalla Cumar Mansuur, Roma TrE-Press, 2012.',
      'Model kasta waxaynu eray walba weydiinnay saddex jeer. Maaddo kasta waa 25 eray. 15 eray kuma jiraan qaamuuska, sidaa darteed inta ugu badan ee la waafaqi karo waa 90%.',
      'Haddii la tiriyo isla erayga oo si kale loo qoray, Opus wuxuu waafaqay 68%, halka Sonnet uu waafaqay 57%.',
      'Kayd xogeed kasta waxaynu ka eegnay jumlado kooban, sidaa darteed tiradu waa ugu yaraan. Macnaha erayada waxaa qiimeeyay Claude, weli qof Soomaali ah ma hubin.',
      'SomaliWeb v1 iyo FineWeb-2 qoraallada qaar way wadaagaan. Qor waa 3,629 jumladood oo ay bulshadu oggolaansho ku bixisay, mana aha qoraal saynis ku saabsan.'],
  },
};
type C = (typeof COPY)['en'];
const LABEL = 270, CELL = 164, GAP = 6;

function Row({ name, small, v, h }: { name: string; small?: string; v: (number | null)[]; h: number }) {
  return (
    <div style={{ display: 'flex', alignItems: 'center', marginTop: GAP }}>
      <div style={{ display: 'flex', flexDirection: 'column', width: LABEL }}>
        <div style={{ display: 'flex', fontSize: 34, fontWeight: 700, color: TEXT }}>{name}</div>
        {small ? <div style={{ display: 'flex', fontSize: 25, color: MUTED }}>{small}</div> : null}
      </div>
      {v.map((x, i) => (
        <div key={i} style={{ display: 'flex', width: CELL, height: h, marginLeft: i ? GAP : 0, borderRadius: 4, alignItems: 'center', justifyContent: 'center', backgroundColor: x === null ? BG : fill(x), color: x === null ? MUTED : onCell(x), fontSize: 40, fontWeight: x === null ? 400 : 700 }}>
          {x === null ? '·' : String(x)}
        </div>
      ))}
    </div>
  );
}

function Fig({ c, lang }: { c: C; lang: string }) {
  return (
    <div lang={lang} style={{ width: '100%', height: '100%', display: 'flex', flexDirection: 'column', backgroundColor: BG, padding: '72px 72px 56px', fontFamily: 'Literata' }}>
      <div style={{ display: 'flex', fontSize: c.size, fontWeight: 700, color: TEXT, lineHeight: 1.2, letterSpacing: '-0.025em' }}>{c.title}</div>
      <div style={{ display: 'flex', marginTop: 20, fontSize: 32, color: MUTED }}>{c.sub}</div>

      <div style={{ display: 'flex', marginTop: lang === 'so' ? 40 : 52, fontSize: lang === 'so' ? 31 : 34, lineHeight: 1.3, fontWeight: 700, color: TEXT }}>{c.aTitle}</div>
      <div style={{ display: 'flex', marginTop: 24, marginBottom: 8, paddingLeft: LABEL }}>
        {c.col.map((n, i) => (
          <div key={n} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', width: CELL, marginLeft: i ? GAP : 0 }}>
            <div style={{ display: 'flex', fontSize: 25, fontWeight: 700, color: TEXT, whiteSpace: 'nowrap', letterSpacing: '-0.02em' }}>{n}</div>
            <div style={{ display: 'flex', fontSize: 23, color: MUTED }}>{c.kind[i]}</div>
          </div>
        ))}
      </div>
      {(['opus', 'sonnet', 'dictionary'] as const).map((r, i) => <Row key={r} name={c.aRows[i][0]} small={c.aRows[i][1]} v={a(r)} h={112} />)}

      <div style={{ display: 'flex', marginTop: 56, alignItems: 'flex-end' }}>
        <div style={{ display: 'flex', width: LABEL, fontSize: 34, fontWeight: 700, color: TEXT }}>{c.bTitle}</div>
        <div style={{ display: 'flex', width: CELL * 5 + GAP * 4, fontSize: 27, color: TEXT, borderBottom: `2px solid ${RULE}`, paddingBottom: 8 }}>{c.bLeft}</div>
        <div style={{ display: 'flex', width: CELL * 2 + GAP, marginLeft: GAP, fontSize: 27, color: TEXT, borderBottom: `2px solid ${RULE}`, paddingBottom: 8, whiteSpace: 'nowrap', letterSpacing: '-0.01em' }}>{c.bRight}</div>
      </div>
      <div style={{ display: 'flex', height: 6 }} />
      {FIELDS.map((g) => <Row key={g} name={c.fields[g]} v={b(g)} h={lang === 'so' ? 88 : 92} />)}

      <div style={{ display: 'flex', flexGrow: 1 }} />
      {c.notes.map((n) => <div key={n} style={{ display: 'flex', marginTop: 8, fontSize: 25, color: MUTED, lineHeight: 1.35 }}>{n}</div>)}
      <div style={{ display: 'flex', marginTop: 22, fontSize: 25, color: TEXT }}>Unkad Labs · unkad.com</div>
    </div>
  );
}

async function main() {
  for (const lang of ['en', 'so'] as const) {
    const resp = new ImageResponse(<Fig c={COPY[lang]} lang={lang} />, { width: 1600, height: 2000, fonts });
    const file = path.join(OUT_DIR, `fig-science-agreement-${lang}.png`);
    fs.writeFileSync(file, Buffer.from(await resp.arrayBuffer()));
    console.log(file);
  }
}

main();
