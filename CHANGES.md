# Changelog of rana-process-sdk


## 0.26 (unreleased)


- Require `sentry-sdk>=3,<4`, matching the sentry-sdk 3.x integration.
- Do not warn about a missing secrets directory when loading settings.
  If `SETTINGS_SECRETS_DIR` (`/etc/secrets`) does not exist, no secrets are loaded.


## 0.25 (2026-11-30)


- Add `job_usage.enabled` setting (default `true`) to allow turning off job usage reporting.


## 0.24 (2026-11-30)


- Support sentry-sdk 3.x in the Sentry integration. Logging integration is configured explicitly to keep the 2.x behaviour.


## 0.23 (2026-11-25)


- Support reporting process time to Rana. Add a heartbeat every 60 seconds while the process is running,
  Also a final succeeded or failed outcome before the run ends. Reporting failures are logged and never fail the process.


## 0.22 (2026-11-10)


- Support prefect >=3,<4 in pyproject.toml.


## 0.21 (2026-10-30)


- Increase the timeout of completing a file upload from 5 s to 30 s.


## 0.20 (2026-10-06)

- Solve directory upload ref by preserving the LakeFS ref returned by the latest upload.
- Use the process provided title for formatted user errors.
- Update process internal error default message


## 0.19 (2026-07-30)


- Fixed bug in schematisation upload.


## 0.18 (2026-07-30)


- Nothing changed (faulty release).


## 0.17 (2026-07-27)


- Increased request timeout of upload_schematisation requests from 10 to 60 seconds.


## 0.16 (2026-07-27)


- Removed RanaContext.schematisation_id.

- Changed handling of schematisation outputs. Now it expects a directory with the schematisation
  files present. The RanaContext creates the schematisation in a project, uploads the files, and
  commits the revision. A commit_message can be provided by the caller.


## 0.15 (2026-06-16)


- Optionally change the retry policy of the HCC (threedi) API client.


## 0.14 (2026-05-11)


- Update default process exception


## 0.13 (2026-04-08)


- Added Dataset.get_ogc_api_features_link.


## 0.12 (2026-01-29)


- Use `default_factory` for DTM interpolate process settings.


## 0.11 (2026-01-27)


- Support DTM interpolate process settings.


## 0.10 (2025-12-29)


- Small fix with reading process description


## 0.9 (2025-11-27)


- Actually the threedi API host setting.


## 0.8 (2025-11-21)


- Fix opted out parameter `log=False` in `set_progress` to be moved from runtime to context.


## 0.7 (2025-10-29)


- Also emit an INFO-level log when `RanaContext.set_progress` is called. This
  can be opted out from by using the parameter `log=False`.


## 0.6 (2025-10-02)


- Extend the `get_dataset` to also include WMS and ATOM Service details.


## 0.5 (2025-09-24)


- Added `data_type_override` to `RanaContext.set_output` and made arguments keyword-only.


## 0.4 (2025-09-22)


- Added Sentry logging for crashed processes.


## 0.3 (2025-09-18)


- Adjust local test default yaml path to `local_test.conf`


## 0.2 (2025-09-16)


- Added `context.get_dataset`.

- Add support for retrieving WCS and WFS links for Rana datasets.

- Change the test settings model.


## 0.1 (2025-09-16)

- Code overhaul from Rana main repository, renaming `rana_sdk` to `rana_process_sdk`.

- Minor change in test setup to be able to run the tests without `settings.yaml`.

- Initial project structure created with cookiecutter and
  [cookiecutter-python-template](https://github.com/nens/cookiecutter-python-template).
