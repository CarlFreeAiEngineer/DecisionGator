#!/usr/bin/env node
'use strict';
// npx decisiongator download            fetch the model now (578 MB, once), for a Docker image or a machine without network
// npx decisiongator "text" "question"   answer one yes/no question
const [first, second] = process.argv.slice(2);
(async () => {
  if (first === 'download' && !second) console.log(`Ready in ${await require('./model.cjs').ready()}`);
  else if (first && second) {
    const p = await require('./index.cjs').isYesP(first, second);
    console.log(`${p >= 0.5 ? 'yes' : 'no'} (probability of yes: ${p.toFixed(3)})`);
  } else {
    console.log('Usage:\n  npx decisiongator "Any chance I could come in Tuesday?" "Is this person asking for an appointment?"\n  npx decisiongator download');
    process.exitCode = first ? 1 : 0;
  }
})().catch((error) => { console.error(error.message); process.exitCode = 1; });
