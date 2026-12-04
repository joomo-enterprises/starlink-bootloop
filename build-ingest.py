#!/usr/bin/env python3
"""Build the mongosh ingest payload for the Starlink Gen 3 bootloop series."""
import json
import re
import os

import markdown

SRC = "/mnt/d/k/internetworking/owlman/Starlink"
PRODUCT = "starlink"
TOPIC_ID = "6b05f6dcdb3012c767d50e74"   # endpoints
USER_ID = "20662f7bd5163d58b8a8cc15"

FIG1 = ('<figure class="article-fig" style="margin-top:1rem">'
        '<img src="https://owlman.info/assets/img/%s/%s" alt=""></figure>')
FIG2 = ('<figure class="article-fig">'
        '<img src="/assets/img/%s/v1/%s" alt="" loading="lazy"></figure>')

HERO = {
    1: "part1-hero.jpg", 2: "part2-userbase.jpg", 3: "part3-uses.jpg",
    4: "part4-alternatives.jpg", 5: "part5-internals.jpg", 6: "part6-failures.jpg",
    7: "part7-fundamental.jpg", 8: "part8-versions.jpg", 9: "part9-chain.jpg",
    10: "part10-fix.jpg",
}

HOMETEXT = {
    1: "A Starlink Gen 3 terminal is a phased array, a modem and a vendor-managed firmware image in a sealed case. It has no console port, no local image and no out-of-band recovery. Ten parts on a dish that depends entirely on the sky.",
    2: "13.6 million subscribers across 174 markets and 11,156 satellites in orbit: the population that matters for this failure is not the consumer base but the idle, stored and backup terminals that generate no telemetry and miss the update deadline.",
    3: "Remote branches, pop-up sites, maritime, aviation, disaster response, cellular backhaul and the backup WAN nobody tests: seven deployments where Starlink is the only path, or the second path is the thing that just failed.",
    4: "Starlink wins on time-to-install anywhere with a view of the sky. Fibre, LTE/5G, GEO VSAT and the other LEO operators each win somewhere else. The comparison explains why so many sites end up with a single vendor and no fallback.",
    5: "The Gen 3 terminal is a phased array, a GPS receiver, a modem and a layered firmware stack: application, platform image, bootloader, flash. The bootloader is supposed to recover; there is no serial console, no JTAG header, no USB mode and no reflash tool.",
    6: "Most Starlink outages are ordinary: snow on the panel, a loose connector, a failed PoE injector, a paused account. The bootloop matters because it looks exactly like one of those faults until the usual fixes fail, and the usual fixes make it worse.",
    7: "A bootlooping dish cannot receive the fix for its own bootloop. A dish that missed the credential cutover cannot download the update that would restore its credentials. Repair requires connectivity, and connectivity requires repair.",
    8: "In a closed fleet, version sprawl is invisible. One build string in an app, if the dish is online, and no way to pin, roll back or stage. The operator cannot fix the sprawl; the operator can only measure it.",
    9: "Two chains lead to the same place: a firmware build that loops at boot, and a terminal that was simply off when the constellation changed its rules. Neither needs an attacker, and both end with a site that has no path.",
    10: "There is no patch to apply: Starlink firmware is closed. What remains is inventory, power-on, verification, triage, early RMA, a spare per critical site, and a second path. The deadline was a dated risk event; it is now a test of how well the estate was documented.",
}


def build_story(part_no: int) -> dict:
    path = os.path.join(SRC, f"part-{part_no:02d}.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()

    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M))
    body = text[fm.end():]

    body = re.sub(r"^# .*$\n", "", body, count=1, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(images/[^)]+\)\n?", "", body, count=1)

    html = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])

    fig1 = FIG1 % (PRODUCT, HERO[part_no])
    fig2 = FIG2 % (PRODUCT, f"part{part_no}.jpg")
    mnext = re.search(r"<p><strong>Next:", html)
    if mnext:
        html = html[:mnext.start()] + fig2 + "\n" + html[mnext.start():]
    else:
        html = html + "\n" + fig2

    bodytext = (fig1 + "\n" + html).strip()
    hometext = " ".join(HOMETEXT[part_no].split())

    print(f"part-{part_no:02d}: slug={meta['slug']} bodychars={len(bodytext)} "
          f"figs={bodytext.count('article-fig')}")

    return {
        "title": meta["title"],
        "slug": meta["slug"],
        "hometext": hometext,
        "bodytext": bodytext,
        "status": "published",
        "comments_enabled": 1,
        "counter": 0,
        "rating_sum": 0,
        "rating_count": 0,
        "language": "en",
        "category_id": 413,
        "legacy_id": None,
        "author_name": "Site Admin",
    }


stories = [build_story(n) for n in range(1, 11)]

js = """const now = new Date();
const topic = ObjectId("%s");
const user = ObjectId("%s");
const stories = %s;
let inserted = 0, updated = 0;
for (const s of stories) {
  s.topic_id = topic; s.user_id = user; delete s._id;
  s.published_at = new Date(now); s.created_at = new Date(); s.updated_at = new Date();
  const r = db.stories.updateOne({slug: s.slug}, {$set: s}, {upsert: true});
  if (r.upsertedCount) inserted++; else if (r.modifiedCount) updated++;
}
print("inserted=" + inserted + " modified=" + updated);
""" % (TOPIC_ID, USER_ID, json.dumps(stories, indent=1))

out = "/home/sardius/.hermes/cache/scratch/starlink-ingest.js"
with open(out, "w", encoding="utf-8") as fh:
    fh.write(js)
print("Wrote", out, "(", len(js), "bytes )")
