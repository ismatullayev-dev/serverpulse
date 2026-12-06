# ServerPulse v2.0

AI-assisted Python learning project for Ismatullayev Kamronbek.
A local disk and TCP health monitor with JSON configuration, timestamped history,
and exit codes suitable for automation. Only monitor systems you are authorized to test.

## Run
Python 3.10+, standard library only.
- python monitor_v2.py
- python monitor_v2.py --report
- python -m unittest discover -v

Edit pulse.example.json to configure disk paths and TCP targets.
The example TCP target requires a local service on port 8000.
Exit code 1 indicates an unhealthy check. Keep history files outside version control.

## Modules
- pulse_checks.py: disk and TCP probes
- pulse_config.py: configuration validation
- pulse_history.py: JSONL persistence
- pulse_service.py: monitor orchestration
- monitor_v2.py: CLI
- test_pulse_v2.py: offline tests

Original main.py remains available.
