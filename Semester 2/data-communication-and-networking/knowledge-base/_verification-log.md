---
kb: "Data Communication and Networking — CNS 3204"
file_role: verification-log
purpose: "Suspected errors found in this unit's material. Currently exam papers only — there are no lecture notes for this unit."
sources_covered: "past papers only"
---

# Verification log — Data Communication and Networking (CNS 3204)

**How to use this.** Where a paper is wrong, the paper file keeps the wrong text in its `[q]` block and
carries a `⚠ VERIFY` marker; the correction lives here and nowhere else. Teach the corrected form, and tell
him the paper is wrong rather than silently fixing it.

There is **no lecture-note material for this unit**, so this log has no V-series (source) entries — only the
P-series below.

---

## Exam papers

Defects in the **assessment papers themselves**. Entry IDs are `P1`, `P2`, … and each is referenced by a
`⚠ VERIFY` marker at the matching question in `past-papers/<paper>.md`.

> **⚠ This unit's P-series is its own.** Never quote a P-number without naming the unit.

| IDs | Paper |
|---|---|
| **P1–P2** | CAT 1, **27 January 2026** |

★ marks the worst defect on each paper. The next entry is **P3**.

---

### P1 · CNS 3204 CAT 1 (27 Jan 2026) — no total printed; the marks sum to 43
- **Paper:** each of the nine questions carries its marks; no paper total, no rubric and no "Page N of M"
  are printed.
- **Issue:** the marks sum to **43**, an unusual total for a one-hour CAT. Nothing on the page shows whether
  a second page exists.
- **How to handle:** treat it as a 43-mark paper. **Ask him whether there was a second sheet.** If there was,
  add it here and recheck the sum.
- **Severity:** completeness unconfirmed.

### P2 · CNS 3204 CAT 1 (27 Jan 2026), Q7(i) — "Number of subnets" with no starting network ★
- **Paper:** "Consider the following IP address: 172.16.0.0/19. Compute the following: i. Number of subnets"
- **Issue:** a count of subnets needs two prefix lengths — the network being divided and the subnet size.
  Only the /19 is given.
- **Usual reading:** 172.16.0.0 is a Class B address, whose default prefix is /16. Dividing a /16 into
  /19s gives $2^{19-16} = 8$ subnets. On that reading (checked with Python's `ipaddress`, 19 Nov 2026):
  - hosts per subnet $= 2^{32-19} - 2 = 8190$
  - subnet mask 255.255.224.0
  - second subnet 172.16.32.0/19, broadcast **172.16.63.255** — counting 172.16.0.0/19 as the first.
- **How to handle:** state the Class B assumption in one line, then work it. Parts (ii) and (iii) do not
  depend on it. Part (iv) also depends on counting 172.16.0.0/19 as the first subnet — say so.
- **Severity:** ambiguity — changes part (i).

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
