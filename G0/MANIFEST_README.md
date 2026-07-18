# MANIFEST — generering og bruk

> **SCAFFOLD.** `MANIFEST_MAL.csv` inneholder kun én eksempelrad med
> `<PLACEHOLDER>`-felt. Det reelle manifestet genereres på Server 2 med
> kommandoen under, FØR enhver flytting av filer (immutable baseline, spm. 11).

## Kolonner

| Kolonne | Betydning |
|---------|-----------|
| `sti` | Relativ sti til filen (fra rot av det som manifesteres) |
| `storrelse_bytes` | Filstørrelse i bytes |
| `sha256` | SHA256-fingeravtrykk |
| `sist_endret` | Filens LastWriteTime |
| `arkivert_til` | Målmappe `ARCHIVE_<SYSTEM>_<ÅÅÅÅ-MM-DD>` (fylles ved flytting) |
| `operator` | Hvem som kjørte manifesteringen |
| `tidsstempel` | Når manifestet ble generert |

## Generer manifest rekursivt (PowerShell)

Kjør i roten av mappen som skal manifesteres. Bytt ut `<ROT>`, `<OPERATOR>` og
`<ARKIVMAAL>`. Kjør FØR flytting; `arkivert_til` settes ved selve arkiveringen.

```powershell
$rot       = "<ROT>"
$operator  = "<OPERATOR>"
$arkivmaal = "<ARKIVMAAL: settes ved flytting, ellers tom>"
$ts        = Get-Date -Format "yyyy-MM-dd HH:mm K"

Get-ChildItem -Path $rot -Recurse -File | ForEach-Object {
    [PSCustomObject]@{
        sti             = (Resolve-Path -Relative $_.FullName)
        storrelse_bytes = $_.Length
        sha256          = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash
        sist_endret     = $_.LastWriteTime.ToString("yyyy-MM-dd HH:mm")
        arkivert_til    = $arkivmaal
        operator        = $operator
        tidsstempel     = $ts
    }
} | Export-Csv -Path ".\MANIFEST_$(Split-Path $rot -Leaf).csv" -NoTypeInformation -Encoding UTF8
```

## Regler

- Manifest genereres **før** flytting; ingenting flyttes uten fingeravtrykk.
- Handelshistorikk, broker-statements og logger **destrueres aldri** — manifestet
  beholdes uansett systemets skjebne.
- Manifestet committes i repo som del av audit-trailen.
- Binære artefakter (`best.pt`, datasett) legges **ikke** i vanlig git — hold dem
  utenfor repo og referer SHA256 i manifestet (evt. Git LFS).
