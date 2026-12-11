// One place that decides where runtime data (accounts, waitlist, visits) is written.
// Set DATA_DIR to a persistent volume in production. WAITLIST_DIR is still honoured for older configs.
const fs = require('fs');
const path = require('path');

const DATA_DIR = path.resolve(process.env.DATA_DIR || process.env.WAITLIST_DIR || path.join(__dirname, '..', 'data'));

// Create the folder and confirm we can write to it. Logs a clear message instead of crashing the server.
function ensureDataDir() {
  try {
    fs.mkdirSync(DATA_DIR, { recursive: true });
    fs.accessSync(DATA_DIR, fs.constants.W_OK);
    return true;
  } catch (e) {
    console.error(`DATA_DIR ${DATA_DIR} is not writable (${e.code}). Accounts, waitlist and visit tracking cannot save. Mount a volume there or set DATA_DIR to a writable path.`);
    return false;
  }
}

module.exports = { DATA_DIR, ensureDataDir };
