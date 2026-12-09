# Eight Sleep connector rules (read-only by default)

Use these rules when reading Eight Sleep measurements or changing the user’s Pod.

- **Read account data.** Default to the six read-only tools: `get_sleep_days`,
  `get_sleep_sessions`, `get_sleep_session`, `get_device_status`,
  `get_temperature_settings`, and `list_alarms`.
- **Confirm device changes.** Call `create_alarm`, `update_alarm`, `delete_alarm`,
  `set_pod_power`, `set_temperature`, or `update_temperature_schedule` only when the
  user explicitly requests a Pod setting or alarm change and confirms the exact change.
- **Report measurements.** Attribute sleep stages, scores, heart rate, heart rate
  variability, respiratory rate, and snoring to the Eight Sleep account and Pod.
  Keep medical advice and diagnosis out of the report.
- **Protect credentials.** Never print, log, or commit Open Authorization (OAuth)
  tokens, authorization codes, or callback Uniform Resource Locators (URLs).
