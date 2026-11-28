# Nightly and release provenance

## Nightly record

Fetch `https://lhcb-nightlies.web.cern.ch/api/v1/nightly/<slot>/<build_id>/` with an HTTP reader. Use the full slot name such as `lhcb-sim11`. When the user asks for the latest build, read `<slot>/latest/` once, record its `build_id`, then use the numbered URL throughout the lookup.

| Record field | How to use it |
| --- | --- |
| `config.projects[].name` and `checkout_opts.url` | Match the requested project and repository. Use the URL when the project name alone is ambiguous. |
| `checkout_opts.commit` | Use the recorded SHA as the base ref. A project’s `version` can be `HEAD` or a moving branch. |
| `checkout_opts.merges` and project `overrides` | Check for changes on top of the base. Entries such as `[1058, "<sha>"]` identify an MR and its pinned revision. A directory override can change only part of the tree. |
| `checkout.projects[project]` | Check the checkout return code, warnings, and source artifact. Use `checkout.build_url` for the checkout log. |
| `builds[platform][project]` and `tests` | Check build and test results for the requested platform when the question concerns what ran. |

For extra merges, overrides, or ambiguous checkout warnings, look for the final tree in the checkout log or the published source artifact identified by the record. Inspect a supplied checkout or a relevant file in that artifact when available. If all you can retrieve is the base, report the base and listed inputs and mark the built file as unverified. A GitLab MR head retrieved today can differ from the recorded revision. The checkout implementation can also discover MRs for some `HEAD` configurations even when the supplied merge list is empty. Check the log or source artifact before treating an ambiguous `HEAD` build as a pure base checkout. Data packages can be tracked under `config.packages` and appear in `checkout.projects` without an application entry in `config.projects`. [Nightly checkout implementation](https://gitlab.cern.ch/lhcb-core/LbNightlyTools/-/blob/209f9eb905f979c41b14edbfd56e89eb19a10e98/python/LbNightlyTools/CheckoutMethods.py#L628)

### Checked example

In `lhcb-sim11/1208`, Boole has version `HEAD`, base `70017e820824cbec53333a943884cefe2226dc8f`, an empty merge list and successful checkout. That SHA is readable in GitLab. Gauss in the same build has base `ca2fc40e69607943485e95dad11fead3293f4030` plus MR `!1058` pinned to `22cd6941d408acd7d0aab9a4884fc57f059d2bd1`. Treat a file from the Gauss base commit as evidence about the base. Use the checkout artifact or log to verify the built file. [Nightly record](https://lhcb-nightlies.web.cern.ch/api/v1/nightly/lhcb-sim11/1208/) · [Boole base tree](https://gitlab.cern.ch/lhcb/Boole/-/tree/70017e820824cbec53333a943884cefe2226dc8f)
