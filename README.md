# Workload Rule Builder & Validator for Splunk

**Download:** [workload_rule_builder_for_splunk-1.1.0.tgz](https://github.com/zmour/workload_rule_builder_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

Workload rules accept exact roles only and break silently when a role, app or index is renamed. The builder expands role wildcards into explicit rules, adds runtime and index conditions and a user message, and a nightly check flags every rule whose predicate points to something that no longer exists. Compute usage per user, role and app helps size the rules.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.



## Pages
- **Overview**: rules, pools and compute usage
- **Rule builder**: wildcard roles to explicit rules
- **Guide**: how to use

## How to use it
1. Check heavy users and apps on *Overview*.
2. Build rules on *Rule builder*; keep dry run on to preview, then apply.
3. Enable *WLM - Validate rule predicates* with an email to catch broken rules.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D hero panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## License

Apache-2.0. Bundled libraries keep their own license.
