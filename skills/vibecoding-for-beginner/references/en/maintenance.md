# Hand over something people can reopen

[繁體中文](../maintenance.md) · [Recovery](recovery.md)

| Intent | First rehearsal and ongoing responsibility |
| --- | --- |
| Reopen a class demo later | Archive a verified version, dependencies, sample data, startup instructions and demo script. Restart in a clean environment. Name the next reviewer. Review unused paid services; obtain permission before shutting them down. |
| Maintain a small personal tool | Assign an owner and run the main path every release. Consider weekly feedback triage and monthly dependency, cost and recovery checks. |
| Operate a public service | Agree on tolerable downtime and data loss. Arrange backups, alerts, primary and substitute owners and communication. Rehearse failover and restoration; measure actual time. |

Without a maintainer, reduce the scope to a demo or limited pilot. Do not claim monitoring or backups you have not set up and tested.

1. Record commit, environment, dependency versions, names of required settings, how to obtain them safely, start/stop steps, healthy result, storage, limitations, cost and owner. Use example data, not secrets.
2. Walk one success and one failure in a clean environment. Confirm previous version, backup, test restore and stop criteria. Report blocked or failed steps and the smallest retest. Publication requires separate scope and permission checks.
3. Have the learner restart the app, complete its main journey and identify the recovery point. For deployed software, verify errors, response time, journey success and cost.
4. Put the owner, substitute, schedule, healthy result, first response, escalation, backup, latest drill, next review date and open items in the [handoff](../../assets/templates/en/HANDOFF.md).

Separate incidents from feature requests. For an incident, go to recovery before adding anything. For a change, reopen only the relevant [workflow](workflow.md) decisions. Before shutdown, confirm export, retention, notifications, integrations, billing and ownership, then follow the approved scope.

Practice a redacted report: “In ___ on version ___ I tried ___. I expected ___ and saw ___. Impact: ___. I preserved ___. Last known working evidence: ___. Please help verify ___.”
