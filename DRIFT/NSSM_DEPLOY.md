# NSSM-deploy — V7 og watchdog som Windows-services

> **SCAFFOLD.** Eksakte nssm-kommandoer med **placeholder-stier**. Kjøres på
> Server 2 av operatør med admin-rettigheter. Ingen ekte stier/hemmeligheter her.
> Lukker handover-punktet: V7 har dødd gjentatte ganger (17 dagers nedetid
> 4.–21. juni [REF]) fordi auto-restart feilet. Service-drift gir stabil
> auto-restart.

## Forutsetninger

- `nssm.exe` tilgjengelig i PATH (eller full sti).
- Hemmeligheter er flyttet til miljøvariabler (`SECRETS_TIL_ENV.md`) — **aldri**
  som klartekst i `AppParameters`.
- Kjør ledeteksten som administrator.

## V7 — installasjon

```bat
REM --- Installer V7 som service ---
nssm install AurumV7 "<PLACEHOLDER: python.exe full sti>"
nssm set AurumV7 AppParameters "-m aurum.run --config <PLACEHOLDER: ultra_scalper.yaml sti>"
nssm set AurumV7 AppDirectory "<PLACEHOLDER: arbeidskopi-rot>"

REM --- Roterende logger (stdout/stderr) ---
nssm set AurumV7 AppStdout "<PLACEHOLDER: logsti>\aurum_v7.out.log"
nssm set AurumV7 AppStderr "<PLACEHOLDER: logsti>\aurum_v7.err.log"
nssm set AurumV7 AppStdoutCreationDisposition 4
nssm set AurumV7 AppStderrCreationDisposition 4
nssm set AurumV7 AppRotateFiles 1
nssm set AurumV7 AppRotateOnline 1
nssm set AurumV7 AppRotateBytes 10485760

REM --- Hemmeligheter via miljø (se SECRETS_TIL_ENV.md) ---
nssm set AurumV7 AppEnvironmentExtra "MT5_PASSWORD=<PLACEHOLDER: settes, ikke i repo>"

REM --- Restart-policy: auto-restart ved død ---
nssm set AurumV7 AppExit Default Restart
nssm set AurumV7 AppRestartDelay 5000
nssm set AurumV7 AppThrottle 5000
nssm set AurumV7 Start SERVICE_AUTO_START
```

## watchdog — installasjon

```bat
nssm install AurumWatchdog "<PLACEHOLDER: python.exe full sti>"
nssm set AurumWatchdog AppParameters "<PLACEHOLDER: scripts_v2\trigger_watchdog.py sti>"
nssm set AurumWatchdog AppDirectory "<PLACEHOLDER: arbeidskopi-rot>"
nssm set AurumWatchdog AppStdout "<PLACEHOLDER: logsti>\watchdog.out.log"
nssm set AurumWatchdog AppStderr "<PLACEHOLDER: logsti>\watchdog.err.log"
nssm set AurumWatchdog AppStdoutCreationDisposition 4
nssm set AurumWatchdog AppStderrCreationDisposition 4
nssm set AurumWatchdog AppRotateFiles 1
nssm set AurumWatchdog AppRotateBytes 10485760
nssm set AurumWatchdog AppEnvironmentExtra "MT5_PASSWORD=<PLACEHOLDER: settes, ikke i repo>"
nssm set AurumWatchdog AppExit Default Restart
nssm set AurumWatchdog AppRestartDelay 5000
nssm set AurumWatchdog Start SERVICE_AUTO_START
```

## Start + reboot-test (verifikasjon)

```bat
nssm start AurumV7
nssm start AurumWatchdog
nssm status AurumV7
nssm status AurumWatchdog
```

- [ ] Begge tjenester `SERVICE_RUNNING`.
- [ ] **Kill-test:** drep V7-prosessen manuelt → NSSM restarter innen
  `AppRestartDelay`. Observert: `<PLACEHOLDER>`
- [ ] **Reboot-test:** start server på nytt → begge tjenester kommer opp
  automatisk uten interaktiv innlogging. Observert: `<PLACEHOLDER>`
- [ ] Logger roterer som forventet ved terskel. Observert: `<PLACEHOLDER>`

> Merk: `common.ini`-fiksen (Account=0, Profile=0) som hindrer AutoTrading
> auto-disable, og `autotrading_recovery.py`, **bevares** — service-drift erstatter
> dem ikke, den stabiliserer prosess-livssyklusen.
