#!/usr/bin/env python3
import argparse
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

STAGES = [
    {
        "slug": "01-governance",
        "part": "01",
        "title": "GOVERN & SET STRATEGY",
        "subtitle": "Authority, scope, policy and funding before technical migration",
        "steps": [
            ["EXECUTIVE", "SPONSOR"],
            ["MIGRATION", "LEAD"],
            ["SCOPE &", "POLICY"],
            ["FUNDING", "& DATES"],
            ["EVIDENCE", "BASELINE"],
        ],
        "evidence": "Charter • named owners • regulatory filter • risk policy • supplier plan",
        "exit": "Accountable owner, approved scope, funded roadmap and explicit evidence rules.",
        "footer": "NO OWNER OR POLICY  =  NO GOVERNANCE GATE",
    },
    {
        "slug": "02-discovery",
        "part": "02",
        "title": "DISCOVER & INVENTORY",
        "subtitle": "Find each public-key use and prove discovery coverage",
        "steps": [
            ["SERVICES", "& DATA"],
            ["CODE &", "DEPENDENCIES"],
            ["RUNTIME &", "CERTIFICATES"],
            ["VENDORS", "& OT"],
            ["COVERAGE", "GAPS"],
        ],
        "evidence": "Function • version • lifetime • trust reach • evidence kind • observation date",
        "exit": "Owned inventory/CBOM with separated functions, current evidence and explicit unknowns.",
        "footer": "A SCANNER MATCH IS A LEAD — NOT A LIVE FINDING",
    },
    {
        "slug": "03-prioritization",
        "part": "03",
        "title": "PRIORITIZE & ROADMAP",
        "subtitle": "Rank by exposure, lifetime, trust and migration time",
        "steps": [
            ["CRYPTOGRAPHIC", "FUNCTION"],
            ["EXPOSURE", "& REACH"],
            ["DATA / SIGNATURE", "LIFETIME"],
            ["TRUST BLAST", "RADIUS"],
            ["RANKED", "BACKLOG"],
        ],
        "evidence": "Default path • HNDL exposure • relying parties • supplier blockers • deadlines",
        "exit": "Dated migration waves with strategies, owners, exceptions and retirement triggers.",
        "footer": "CONFIDENTIALITY AND SIGNATURES ARE RANKED SEPARATELY",
    },
    {
        "slug": "04-architecture",
        "part": "04",
        "title": "ARCHITECTURE & IMPLEMENTATION",
        "subtitle": "Final standards, protocol profiles and controlled crypto-agility",
        "steps": [
            ["SELECT FIPS", "PROFILE"],
            ["SELECT", "PROTOCOL"],
            ["CRYPTO-", "AGILITY"],
            ["SIZE &", "PERFORMANCE"],
            ["READERS BEFORE", "WRITERS"],
        ],
        "evidence": "Exact versions • key/trust design • capacity budgets • rollback • build manifest",
        "exit": "Approved working design with tested key operations and safe migration sequencing.",
        "footer": "USE STANDARDIZED HYBRIDS — NEVER INVENT A COMBINER",
    },
    {
        "slug": "05-verification",
        "part": "05",
        "title": "VERIFY, RED-TEAM & DEPLOY",
        "subtitle": "Prove correct implementation and observed use before expansion",
        "steps": [
            ["FINAL-STANDARD", "KATs"],
            ["INTEROPERABILITY", "& CAPACITY"],
            ["NEGATIVE &", "DOWNGRADE"],
            ["CONTROLLED", "CANARY"],
            ["LIVE", "EVIDENCE"],
        ],
        "evidence": "Vector source • test matrix • authorization • authentication • retest record",
        "exit": "Reproducible tests, independent review and live evidence for the deployed scope.",
        "footer": "HYBRID KEY EXCHANGE  ≠  POST-QUANTUM AUTHENTICATION",
    },
    {
        "slug": "06-assurance",
        "part": "06",
        "title": "OPERATIONAL ASSURANCE & RETIREMENT",
        "subtitle": "Keep evidence current and remove classical-only paths safely",
        "steps": [
            ["STARTUP", "SELF-TESTS"],
            ["RUNTIME", "OBSERVATION"],
            ["DRIFT", "ALERTS"],
            ["EXCEPTION", "EXPIRY"],
            ["CLASSICAL", "RETIREMENT"],
        ],
        "evidence": "Fresh observations • alert owner • fallback metrics • recovery test • approval",
        "exit": "Continuous assurance with evidence-based classical retirement and reassessment triggers.",
        "footer": "EVIDENCE EXPIRES — RETEST AFTER EVERY MATERIAL CHANGE",
    },
]


def lines(value, x, y, size=22, color="#10233F", weight=500, anchor="middle", line_height=30):
    output = []
    for index, value_line in enumerate(value):
        output.append(
            f'<text x="{x}" y="{y + index * line_height}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(value_line)}</text>'
        )
    return "\n".join(output)


def wrapped(value):
    return textwrap.wrap(value, width=58, break_long_words=False)


def render(stage):
    title = escape(stage["title"])
    description = escape(stage["subtitle"] + ". " + stage["exit"])
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">',
        f'<title id="title">PQC Readiness Part {stage["part"]}: {title}</title>',
        f'<desc id="desc">{description}</desc>',
        '<rect width="1600" height="900" fill="#F7F5EF"/>',
        '<path d="M0 0H1600V900H0Z" fill="none" stroke="#D9DDD8" stroke-width="2"/>',
        '<path d="M70 85H1530M70 220H1530M70 780H1530" stroke="#D9DDD8" stroke-width="2"/>',
        f'<text x="70" y="60" font-family="Arial, sans-serif" font-size="18" font-weight="700" letter-spacing="3" fill="#008C8C">PQC READINESS SERIES  •  PART {stage["part"]}</text>',
        '<g font-family="Arial, sans-serif">',
        f'<text x="70" y="145" font-size="46" font-weight="800" fill="#10233F">{title}</text>',
        f'<text x="70" y="190" font-size="24" font-weight="400" fill="#42526A">{escape(stage["subtitle"])}</text>',
    ]
    for index, step in enumerate(stage["steps"]):
        x = 70 + index * 296
        parts.extend([
            f'<rect x="{x}" y="275" width="250" height="210" rx="18" fill="#FFFFFF" stroke="#10233F" stroke-width="3"/>',
            f'<rect x="{x}" y="275" width="250" height="14" rx="7" fill="#008C8C"/>',
            f'<circle cx="{x + 38}" cy="326" r="22" fill="#10233F"/>',
            f'<text x="{x + 38}" y="334" font-size="20" font-weight="700" fill="#FFFFFF" text-anchor="middle">{index + 1}</text>',
            lines(step, x + 125, 385, size=21, weight=700, line_height=32),
        ])
        if index < len(stage["steps"]) - 1:
            arrow_x = x + 262
            parts.append(
                f'<path d="M{arrow_x} 375H{arrow_x + 24}M{arrow_x + 14} 365L{arrow_x + 26} 375L{arrow_x + 14} 385" fill="none" stroke="#E7A928" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    parts.extend([
        '<rect x="70" y="545" width="700" height="180" rx="18" fill="#E3F1EE"/>',
        '<text x="105" y="590" font-size="20" font-weight="800" letter-spacing="2" fill="#006E6E">KEY EVIDENCE</text>',
        lines(wrapped(stage["evidence"]), 105, 635, size=23, color="#10233F", weight=500, anchor="start", line_height=34),
        '<rect x="830" y="545" width="700" height="180" rx="18" fill="#FFF0D2"/>',
        '<text x="865" y="590" font-size="20" font-weight="800" letter-spacing="2" fill="#8A5B00">STAGE EXIT</text>',
        lines(wrapped(stage["exit"]), 865, 635, size=23, color="#10233F", weight=500, anchor="start", line_height=34),
        f'<text x="800" y="840" font-size="20" font-weight="800" letter-spacing="1" fill="#10233F" text-anchor="middle">{escape(stage["footer"])}</text>',
        '</g>',
        '</svg>',
    ])
    return "\n".join(parts) + "\n"


def generate(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for stage in STAGES:
        path = output_dir / f"stage-{stage['slug']}.svg"
        path.write_text(render(stage), encoding="utf-8")
        paths.append(path)
    return paths


def main():
    parser = argparse.ArgumentParser(description="Generate the six editable PQC series infographics")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "series")
    args = parser.parse_args()
    for path in generate(args.output):
        print(path)


if __name__ == "__main__":
    main()
