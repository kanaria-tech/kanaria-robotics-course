# E6 facts (all sources opened on 26 or 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**Laws, read in the official texts**
- Cyber Resilience Act, `eu2024-2847`. Scope and exceptions: Article 2. Risk assessment, also for health and safety of users: 13(2). The support period fits the expected time of use; at least five years, or the expected time of use if this is shorter: 13(8). Each security update stays available for at least ten years or for the rest of the support period, whichever is longer: 13(9). End date of support (month and year) at the time of purchase: 13(19). Reports of an actively exploited weak point: without undue delay and at the latest within 24 hours and 72 hours, final report no later than 14 days after a corrective or mitigating measure is available; severe incident that affects the security of the product, 14(3): final report within one month after the 72-hour report; users are informed, 14(8): Article 14. A repaired weak point is published once the update is available; in cases with good reasons later: Annex I, Part II, point 4. Dates: Article 71(2): 11 June 2026 for Chapter IV (bodies that check products), 11 September 2026 for Article 14 (reports), 11 December 2027 for the rest. Products placed on the market before 11 December 2027: the other rules only after a substantial modification, 69(2), but the duty to report holds for them, too, 69(3). Security updates free of charge, unless a maker and a business user have agreed on something else for a tailor-made product: Annex I, Part II, point 8. Excluded are products to which Regulations (EU) 2017/745, 2017/746 and 2019/2144 apply (2019/2144, Article 2: vehicles of the categories M, N and O, that is cars, buses, lorries and trailers), products certified under 2018/1139, Directive 2014/90/EU, and products made only for national security or defence. The main slides give the simple rule, the exceptions stand in the notes and in E6.G12. The same facts stand in E3. Annex I, Part I (properties) and Part II (handling of weak points).
- Reporting platform of ENISA in operation: `enisa_srp`; page of the Commission about the reports: `eu_cra_reporting`.
- Machinery Regulation, `eu2023-1230`: Annex III, 1.1.9 "Protection against corruption" and 1.2.1 (quotation "reasonably foreseeable malicious attempts from third parties leading to a hazardous situation"). Applies from 20 January 2027.
- Radio rules: `eu2022-30` (network; personal data if they are handled; fraud if money can be moved), applied since 1 August 2025 (date set by `eu2023-2444`); repealed from 11 December 2027 by `eu2026-339`.
- Türkiye: law no. 7545, `tr7545`, accepted 12 March 2025, Resmî Gazete 19 March 2025 no. 32846, in force since its publication; Article 7 (measures; reports without delay). GDPR `eu2016-679`, KVKK `kvkk6698`: as in E3.

**Standards: public pages only, the full texts were not opened**
- IEC 62443-3-2, 3-3, 4-1, 4-2 (`iec62443_*`): title pages in the IEC web store. The exact words that describe the four security levels were not found in a primary source, so the lecture only says that there are levels.
- EN 50742:2026 (`en50742_2026`): news page of CEN and CENELEC, 11 December 2026. We found no citation in the Official Journal on 27 December 2026.

**Guides and methods**
- Passwords: `nist_sp800_63b` (revision 4, July 2025: 15 characters if it is the only proof, 8 with a second one, no rules about kinds of signs, no change without a reason, block list; password managers and automatic filling must be allowed, pasting should be). No common factory password: `etsi303645`.
- Separation of networks, work by hand, independent safety systems: `nist_sp800_82`. Bad day: `nist_sp800_61`. Erasing: `nist_sp800_88`. Protect, detect, recover: `nist_sp800_193`.
- Least privilege, fail-safe defaults, psychological acceptability: `saltzer1975`.
- Four questions: `threat_manifesto`. CVSS 0 to 10: `cvss4`. EPSS, 30 days: `epss_first`. Known weak points in packages: `osv_dev`. Way of a report: `certcc_cvd`, `rfc9116`.
- RSA: `rivest1978`, `nist_fips186_5`. HMAC: `rfc2104` (used "between two parties that share a secret key": a correct seal shows that somebody with the key wrote the message, not which device), `python_hmac` (compare_digest). SHA-256: `nist2015sha`. Ed25519, 64 bytes: `rfc8032`. Window of numbers: `rfc6479`.
- Updates: `rfc9019`, `tuf_spec` (four roles), `uptane_std` (release counter, hardware identifier). `python_pickle` ("Only unpickle data you trust."), `safetensors_docs`.

**Robot systems, from their own documents**
- ROS 2: `ros2_docs_security` (off by default; quotation "will still launch successfully but without security features"; Enforce), `ros2_docs_sros2_setup` (tutorial for Lyrical: first a folder `~/sros2_demo`, then the commands and the three settings; no protected communication between different DDS products), `ros2_docs_access` (list of rights), `ros2_design_dds` (parts of DDS security that are used), `ros2_design_enclaves` (six files; two roles, identity and permissions, by default with one certificate and one private key). Not measured: Docker was not available on this computer.
- Cost of protection in ROS 2, old versions of 2018: `kim2018ros` ("almost doubled in some instances"). Way of working: `mayoral2022sros2`.
- MAVLink 2: `mavlink_signing` (13 bytes, 48 bits of time in steps of 10 µs since 1 January 2015; a wrong signature must not change the stored time). VDA 5050: `vda5050` (security is left to the configuration of the broker).

**Own numbers**
- Exercise `E6_who_said_drive`: 30 days in Webots for each of 24 settings (`E6_webots_experiments.py`, `E6_webots_runs.json`), day 1 in detail (`E6_webots_traces.py`). "Wrong commands accepted" counts every message of another sender, every damaged one and every old one that has passed the checks. If several arrive in one time step, all are counted, and the last accepted one goes to the lowest layer. After the second audit the program was corrected (arrival only inside the green circle, distance to the whole line, counting until the cart stands, first numbers of the other tablets). 67 of the 720 runs were repeated with the new program and had the same end, time, commands, touches and speed, so the other runs were kept. The distance from the line is stored only for the new runs. 200 days with a simplified cart without Webots (`E6_exercise_without_webots.py`, `E6_days.json`).
- Seals, small signature, windows, alarm limits, bytes, times: `E6_numbers.py`, `E6_numbers.json`. The table of rights and its seven tests: `E6_rights_example.py`.
- The ten years of a robot, the week of rights and the release list are invented examples and are named as such.

**Websites that refuse programs were not used.** EUR-Lex: the texts came from the interface of the Publications Office. docs.ros.org: the source texts of the documentation on GitHub and design.ros2.org. Pages of ISO and IEC other than the web store: not used.

# What was left out, and why
- Everything that explains how protection is broken, names of programs for it, and lists of weak products: this lecture is about protection only. Dangers are named in one general sentence.
- Real incidents with robots: they need details that do not help a defender. The opening is an invented accident.
- Internals of ciphers, exchange of keys, curves: the reader needs to know what a method promises, not how to build it.
- Parts lists, waves and staged release of updates: E4.3, E4.6, D4.6. Risk assessment and laws in general: E3. Orders and fleet managers: E1.6. Text from cameras as data: C6.6. Watchdog: C1.4.
