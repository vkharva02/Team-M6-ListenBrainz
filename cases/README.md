# Historical individual cases and current final narratives

The five PDFs below are the authors' **Module 11 / MVP individual submissions**,
preserved as supplied. Their screenshots, data version and open-change-request
statements describe that earlier product. They are source history, not the final
live-app evidence and not additional current submission instructions.

The refreshed final cases, current public screenshots, interpretations and next
actions are in root [validation.md](../validation.md) and
[validation.pdf](../validation.pdf), Part 2. They are rewritten around the final
app rather than appending outdated individual PDFs. Authors must review and own
their refreshed judgments before final hand-in.

| Author | Historical individual PDF | Final case location and decision |
|---|---|---|
| Vishnu Kharva | [Maya case](vishnu-maya-case.pdf) | Part 2.1: campus-radio host choosing artists to research; distinguish account breadth/intensity without claiming campus demand. |
| Zimeng Yang | [Nora/Waxahatchee case](nora-waxahatchee-study-case-final.pdf) | Part 2.2: whether to commission a study from a period difference; check existing reports first. |
| Amyle Duong | [Lena/Mitski case](lena-mitski-study-case-final.pdf) | Part 2.3: whether repeated single-song activity warrants catalog-discovery research; do not authorize a campaign from it alone. |
| Tara Afshari | [Elena/Lady Gaga case](elena-lady-gaga-case.pdf) | Part 2.4: report reviewed collaboration scope beside the exact-credit baseline. |
| Derek Wu | [Theo/Arcade Fire case](derek-theo-case-final.pdf) | Part 2.5: how reviewed credit variants and historical activity affect a provisional artist comparison. |

Current runtime data is `20261019-v2`. Elena's reviewed group is now **1,173 plays
from 479 accounts**, a +68-play/+38-account scope difference from exact Lady Gaga.
The older PDF's 1,172/478 belongs to v1; one encoded Bradley Cooper-credit play
and account now join the canonical scope. The migration is explained in final
validation and `evidence/data-version-change.json`.

CR-11, CR-12, CR-13 and CR-14 are implemented in final code and recorded in the
root change-request log. The original PDFs' request text remains historical.
Elena's proposed duplicate CR-11 is tracked as CR-14. The restored
[Theo check command](check_theo_credits.py) reads current data; maintained final
cross-checks are in `scripts/validate_cases.py`.

The final deliverable is one team ZIP with root README, validation, response
letter and actual video file. The earlier individual PDF upload was a separate
Module 11 requirement, not a newly imposed final submission step. See the
[final checklist](../SUBMISSION_CHECKLIST.md). R6's real address-bar video opening
and R7's original-file verification remain outstanding.
