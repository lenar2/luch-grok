# Public release gates for the Grok Build package

UNKNOWN is not PASS. A public repository or an HTTP 401 is not evidence of onboarding.

| Gate | What it requires | State for this package |
| --- | --- | --- |
| G01 Source and license | Client files only, Apache-2.0, no secrets, public core MCP | Inspectable in this repo. Not an independent critic PASS. |
| G02 Anonymous denial | Unauthenticated call to the packaged MCP is denied | Observed for this URL: HTTP 401 and a Bearer challenge. Not an OAuth login. |
| G03 New user | A fresh reviewer can enroll without owner rights | UNKNOWN / HOLD |
| G04 OAuth in Grok Build | The host starts consent for this plugin | UNKNOWN / HOLD. A connected LUCH account already present in one Grok Build session is not this gate. |
| G05 Own device | Reviewer pairs their own test device | UNKNOWN / HOLD |
| G06 Read-only action | Synthetic approved read through this plugin | UNKNOWN / HOLD |
| G07 Tenant separation | Cross-tenant and forbidden path denied | UNKNOWN / HOLD |
| G08 Revocation | Revoked grant stays denied | UNKNOWN / HOLD |
| G09 Catalog install | xAI merges the pinned catalog PR and a clean Grok Build install sees the 12 skills | NOT MERGED by this package alone |
| G10 Publisher approval | xAI lists the plugin | UNKNOWN / HOLD until the catalog PR is merged |
| Grok Chat | Ordinary Grok Chat discovery | NOT THIS PACKAGE. Do not claim it. |

No receipt, no PASS. Do not use an owner session as proof of a new tenant.
