# Oracle Fusion Cloud ERP Audit Add-on for Splunk

**Download:** [TA-oracle_fusion_audit_for_splunk-1.0.0.tgz](https://github.com/zmour/TA-oracle_fusion_audit_for_splunk/releases/latest)

Audit history of Oracle Fusion Cloud Applications (ERP, HCM, SCM): changes to business objects, users and roles, with old and new values. Mapped to CIM Change.

- Version: 1.0.0
- Author: Ali Zemour (ali.zemour@gmail.com)
- Works with: Splunk Cloud Platform, Splunk Enterprise 9.x and 10.x, Splunk Enterprise Security
- CIM data models: Change

## Data collected

| Input | Source type | CIM |
|---|---|---|
| Audit history | `oracle:fusion:audit` | Change |

## Install

1. Install the add-on on the search heads. On Splunk Enterprise with a distributed setup, install it on the heavy forwarder that runs the inputs and on the indexers too.
2. Splunk Cloud: install it from the app browser, inputs run on the search head (Victoria Experience) or on the IDM (Classic Experience).

## Get access to the source

1. In Setup and Maintenance, open Manage Audit Policies, and turn on the audit of the objects that you need.
2. Create an integration user with a role that holds the privilege View Audit History.
3. The names of the products are in the view FND_AUDIT_WEBAPP_AM of your environment.

## Configure

1. Open the add-on, then **Configuration > Account > Add**. Secrets are encrypted by Splunk.
2. If your Splunk server goes through a proxy, fill in **Configuration > Proxy**. Every call of the add-on uses it.
3. Open **Inputs > Create New Input**, choose the account, the index and the interval.

## Check

```
sourcetype IN ("oracle:fusion:audit") | stats count by sourcetype, event_class
```

Logs of the add-on: `index=_internal source=*ta-oracle_fusion_audit_for_splunk*`. Set the level to DEBUG in **Configuration > Logging** for details.

## How the collection works

- The position is kept in the KV store: a restart neither loses nor repeats events.
- HTTP 429 and 5xx answers are retried up to 5 times, with the delay asked by the service (Retry-After).
- If a poll fails half-way, the next one fills the gap. Delivery is at least once.
- Only https is allowed, and redirects are refused so that a credential never reaches another host.

## Third-party software

requests, urllib3, certifi, idna, charset-normalizer, PySocks, solnlib, splunktaucclib, splunk-sdk, defusedxml, sortedcontainers. Their licenses are in the `lib` folder.

Oracle Fusion Cloud is a trademark of its owner. This add-on is not affiliated with or endorsed by Oracle Fusion Cloud.

## License

Apache-2.0. Bundled libraries keep their own license.

## Release notes 1.0.1

- Fixed: the bundled Python libraries now work with both Python 3.9 and Python 3.13. Version 1.0.0 failed to start on Python 3.9.

## Screenshots

The values are samples.

![Inputs](.github/screenshots/1_inputs.png)

![New input](.github/screenshots/2_new_input.png)

![Account](.github/screenshots/3_account.png)

![New account](.github/screenshots/4_new_account.png)

![Proxy](.github/screenshots/5_proxy.png)
