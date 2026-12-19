"""Build tidy CSVs from FiveThirtyEight's presidential poll files, as archived by the Internet Archive.

ABC News closed FiveThirtyEight in March 2025 and its projects.fivethirtyeight.com data files now redirect,
so the sources are the Wayback Machine raw (id_) copies of 6 March 2025, kept in archive/:
  trump_approval_topline-2025-03-06.csv     .../trump-approval-data/approval_topline.csv (first term, daily model)
  president_polls_historical-2025-03-06.csv .../polls-page/data/president_polls_historical.csv (2020 and 2024 general election)
  president_approval_polls-2025-03-06.csv   .../polls-page/data/president_approval_polls.csv (second term, to March 2025)

Writes data/trump-approval-2017-2021.csv, data/general-election-polls.csv, data/approval-polls-2025.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
FLAG = {"true": "yes", "false": "no", "": ""}
POP = {"lv": "likely voters", "rv": "registered voters", "a": "adults", "v": "voters", "": ""}


def iso(s, fmt="%m/%d/%y"):
    return datetime.datetime.strptime(s.strip(), fmt).date().isoformat() if s.strip() else ""


def write(name, head, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def main():
    top = []
    for r in csv.DictReader(open(A / "trump_approval_topline-2025-03-06.csv", newline="")):
        top.append([iso(r["modeldate"], "%m/%d/%Y"), r["subgroup"].lower(), *(f"{float(r[k]):.1f}" for k in
                    ("approve_estimate", "approve_lo", "approve_hi", "disapprove_estimate", "disapprove_lo", "disapprove_hi"))])
    top.sort()
    assert len(top) == 3 * 1459 and top[0][0] == "2017-01-23" and top[-1][0] == "2021-01-20", (len(top), top[0], top[-1])
    write("trump-approval-2017-2021.csv", ["date", "group", "approve", "approve_low", "approve_high", "disapprove", "disapprove_low", "disapprove_high"], top)

    polls, seen = [], set()
    for r in csv.DictReader(open(A / "president_polls_historical-2025-03-06.csv", newline="")):
        key = (r["question_id"], r["candidate_id"])
        assert key not in seen, key
        seen.add(key)
        polls.append([r["cycle"], r["state"] or "National", r["poll_id"], r["question_id"], r["pollster"].strip(), r["sponsors"].strip(),
                      r["methodology"], iso(r["start_date"]), iso(r["end_date"]), r["sample_size"], POP[r["population"]],
                      "yes" if r["hypothetical"] == "true" else "no", FLAG[r["tracking"].lower()], FLAG[r["internal"].lower()], r["partisan"],
                      r["numeric_grade"], r["ranked_choice_round"], r["candidate_name"], r["party"], r["answer"], r["pct"], r["url"]])
    assert len(polls) > 34000, len(polls)
    polls.sort(key=lambda x: (x[0], x[8], int(x[2]), int(x[3])))
    write("general-election-polls.csv", ["cycle", "state", "poll_id", "question_id", "pollster", "sponsors", "methodology",
          "start_date", "end_date", "sample_size", "population", "hypothetical", "tracking", "internal", "partisan", "pollster_grade",
          "ranked_choice_round", "candidate", "party", "answer", "pct", "url"], polls)

    ap = []
    for r in csv.DictReader(open(A / "president_approval_polls-2025-03-06.csv", newline="")):
        ap.append([r["poll_id"], r["question_id"], r["politician"], r["pollster"].strip(), r["sponsors"].strip(), r["methodology"],
                   iso(r["start_date"]), iso(r["end_date"]), r["sample_size"], POP[r["population"]], r["numeric_grade"],
                   r["yes"], r["no"], r["url"]])
    ap.sort(key=lambda x: (x[7], int(x[1])))
    assert len({x[1] for x in ap}) == len(ap)
    write("approval-polls-2025.csv", ["poll_id", "question_id", "president", "pollster", "sponsors", "methodology", "start_date",
          "end_date", "sample_size", "population", "pollster_grade", "approve", "disapprove", "url"], ap)
    print(f"topline {len(top)} rows; general-election polls {len(polls)} rows; approval polls {len(ap)}")


if __name__ == "__main__":
    main()
