/**
 * Export the committed Phase 1 synthetic SQL fixture to Power BI-ready CSVs.
 * This is a deliberately narrow parser for the deterministic generated fixture.
 * It does not execute SQL, access credentials, or connect to a database.
 */
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = resolve(here, "../02-data/synthetic-dataset/synthetic_dataset.sql");
const output = join(here, "source-csv");
const expectedBlob = "9026b05b5613061f4e356aa396ad87d12ad37837";
const expected = {
  users: [80, ["user_id"]],
  profiles: [80, ["user_id"]],
  tasks: [521, ["task_id"]],
  routines: [40, ["routine_id"]],
  routine_items: [96, ["routine_item_id"]],
  routine_checkins: [632, ["routine_checkin_id"]],
  routine_item_checkins: [1520, ["routine_item_checkin_id"]],
  billing_plans: [2, ["plan_id"]],
  billing_subscriptions: [25, ["subscription_id"]],
  acquisition_touches: [300, ["acquisition_id"]],
  product_events: [1475, ["event_id"]],
  subscription_revenue: [54, ["subscription_id", "month_start_date"]],
};

// Git on Windows can materialize CRLF line endings; normalize only those
// line endings before checking the canonical Git blob.
const input = Buffer.from(readFileSync(source, "utf8").replaceAll("\r\n", "\n"), "utf8");
const blob = createHash("sha1")
  .update(`blob ${input.length}\0`)
  .update(input)
  .digest("hex");
if (blob !== expectedBlob) {
  throw new Error("SQL fixture differs from the validated release. Review and version the export contract before changing the pinned source.");
}

function parseTuple(body) {
  const fields = [];
  let i = 0;
  while (i < body.length) {
    while (body[i] === " ") i++;
    let value = "";
    if (body[i] === "'") {
      i++;
      let closed = false;
      while (i < body.length) {
        const c = body[i++];
        if (c === "'") {
          if (body[i] === "'") { value += "'"; i++; }
          else { closed = true; break; }
        } else value += c;
      }
      if (!closed) throw new Error("Unterminated quoted SQL literal");
    } else {
      const start = i;
      while (i < body.length && body[i] !== ",") i++;
      const token = body.slice(start, i).trim();
      if (/^(NULL|TRUE|FALSE)$/.test(token)) {
        value = token === "NULL" ? null : token.toLowerCase();
      } else if (/^-?\d+(?:\.\d+)?$/.test(token)) {
        value = token;
      } else throw new Error(`Unsupported SQL literal: ${token}`);
    }
    fields.push(value);
    while (body[i] === " ") i++;
    if (i === body.length) break;
    if (body[i++] !== ",") throw new Error("Expected comma after SQL literal");
  }
  return fields;
}

const tables = new Map();
let active = null;
for (const line of input.toString("utf8").split(/\r?\n/)) {
  const header = /^INSERT INTO (\w+) \(([^)]+)\) VALUES$/.exec(line);
  if (header) {
    if (active || tables.has(header[1]) || !Object.hasOwn(expected, header[1])) {
      throw new Error(`Unexpected INSERT: ${header[1]}`);
    }
    active = { name: header[1], columns: header[2].split(", "), rows: [] };
  } else if (active) {
    const tuple = /^\((.*)\)([,;])$/.exec(line);
    if (!tuple) throw new Error(`Invalid tuple in ${active.name}`);
    const row = parseTuple(tuple[1]);
    if (row.length !== active.columns.length) throw new Error(`Column count mismatch in ${active.name}`);
    active.rows.push(row);
    if (tuple[2] === ";") {
      tables.set(active.name, active);
      active = null;
    }
  }
}
if (active || tables.size !== Object.keys(expected).length) throw new Error("Incomplete dataset");

function indexOf(table, field) {
  const i = table.columns.indexOf(field);
  if (i < 0) throw new Error(`Missing ${table.name}.${field}`);
  return i;
}
for (const [name, [count, keys]] of Object.entries(expected)) {
  const table = tables.get(name);
  if (!table || table.rows.length !== count) throw new Error(`Unexpected row count for ${name}`);
  const keyIndices = keys.map(key => indexOf(table, key));
  const distinct = new Set();
  for (const row of table.rows) {
    const parts = keyIndices.map(i => row[i]);
    if (parts.some(value => value === null || value === "")) throw new Error(`Null key in ${name}`);
    distinct.add(JSON.stringify(parts));
  }
  if (distinct.size !== count) throw new Error(`Duplicate key in ${name}`);
}

function validateForeignKey(child, field, parent, parentField, nullable = false) {
  const from = tables.get(child), to = tables.get(parent);
  const fi = indexOf(from, field), ti = indexOf(to, parentField);
  const allowed = new Set(to.rows.map(row => row[ti]));
  if (!from.rows.every(row => (nullable && row[fi] === null) || allowed.has(row[fi]))) {
    throw new Error(`Orphan key: ${child}.${field}`);
  }
}
for (const table of ["profiles", "tasks", "routines", "routine_items", "routine_checkins", "routine_item_checkins", "billing_subscriptions", "product_events", "subscription_revenue"]) {
  validateForeignKey(table, "user_id", "users", "user_id");
}
validateForeignKey("acquisition_touches", "user_id", "users", "user_id", true);
validateForeignKey("routine_items", "routine_id", "routines", "routine_id");
validateForeignKey("routine_checkins", "routine_id", "routines", "routine_id");
validateForeignKey("routine_item_checkins", "routine_item_id", "routine_items", "routine_item_id");
validateForeignKey("routine_item_checkins", "routine_checkin_id", "routine_checkins", "routine_checkin_id");
validateForeignKey("billing_subscriptions", "plan_id", "billing_plans", "plan_id");
validateForeignKey("subscription_revenue", "plan_id", "billing_plans", "plan_id");
validateForeignKey("subscription_revenue", "subscription_id", "billing_subscriptions", "subscription_id");

const csv = value => value === null ? "" : /[",\r\n]/.test(String(value))
  ? `"${String(value).replaceAll('"', '""')}"`
  : String(value);
mkdirSync(output, { recursive: true });
const manifest = {
  data_classification: "fully synthetic; not actual PROTANNI performance",
  source_git_blob: blob,
  period: "2026-01-01 to 2026-06-30 (synthetic observation period)",
  null_encoding: "empty CSV field",
  tables: {},
};
for (const [name, table] of tables) {
  const content = [table.columns, ...table.rows].map(row => row.map(csv).join(",")).join("\n") + "\n";
  writeFileSync(join(output, `${name}.csv`), content, "utf8");
  manifest.tables[name] = {
    rows: table.rows.length,
    columns: table.columns,
    primary_key: expected[name][1],
    sha256: createHash("sha256").update(content).digest("hex"),
  };
}
writeFileSync(join(output, "manifest.json"), JSON.stringify(manifest, null, 2) + "\n", "utf8");
console.table(Object.fromEntries(Object.entries(manifest.tables).map(([name, v]) => [name, v.rows])));
console.log(`Exported ${tables.size} CSV tables to ${output}. Key and row-count checks passed.`);
