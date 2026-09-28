# L1PF NtupleProducer — CRAB production

Each job runs a two-step chain via `toexecute.sh`:
1. **TP skimmer** — from one of the `python/runInputs*.py`
2. **PF dumper** — `cmsRun test_runPerformanceNtupleTKlep_cfg.py`

Output file per job: `perfNano.root`, stored on `T2_CH_CERN`.

## 0. Environment setup

```bash
# sources CRAB3 and initialises a 7-day VOMS proxy
source setupCrab.sh   
```

## 1. Dump a filelist if private sample
If running on a pivate sample not published on DAS or on a specific set of `.root` files build the filelist first:
```bash
python3 data/makefilelist.py <input_dir> data/<output_filelist>.txt
```
Example:
```bash
python3 data/makefilelist.py /eos/cms/.../BsTauTau3piMu_v2/ data/filelist_BsTauTau3piMu_v2.txt
```
The script writes one absolute file path per line and refuses to overwrite an existing file.

## 2. Submit to CRAB
### 2a. Run on a private filelist
Example:
```bash
python3 submitterCRAB.py \
    --config ../python/runInputs140X.py \
    --executable toexecute.sh \
    --filelist data/filelist_BsTauTau3piMu_v2.txt \
    --tag private \
    -v 2 \
    -n 10
```

### 2b. Run on a central DAS dataset
Example:
```bash
python3 submitterCRAB.py \
    --config ../python/runInputs140X.py \
    --executable toexecute.sh \
    --dataset /MinBias_TuneCP5_14TeV-pythia8/Phase2Spring24DIGIRECOMiniAOD-PU200ALCA_140X_mcRun4_realistic_v4-v2/GEN-SIM-DIGI-RAW-MINIAOD \
    --tag central \
    -v 1 \
    -n 5
```

`--filelist` and `--dataset` are mutually exclusive.

### Key options

| Option | Default | Description |
|---|---|---|
| `--config` | *(required)* | CMSSW Python config (`PSet.py` template) |
| `-e/--executable` | *(required)* | Shell script with the job chain |
| `--filelist` | — | Input filelist (one LFN/path per line) |
| `--dataset` | — | Central DAS dataset name |
| `--process_name` | `BsTauTau3piMu` | Physics process label |
| `--campaign` | `Phase2-PU200` | Campaign tag |
| `-t/--tag` | — | Free-form label (e.g. `private`, `test`) |
| `-v/--version` | `v0` | Version number |
| `-n/--splitperjob` | `1000` | Files per CRAB job |
| `-N/--totalUnits` | `-1` (all) | Total files to process |
| `-o/--output_dir` | `/store/group/phys_bphys/cbasile/...` | EOS output path (no `/eos/cms` prefix) |
| `--dryrun` | — | Print config without submitting |

### Output naming
CRAB builds the output dataset path as:
```
<output_dir>/<process_name>_<campaign>_L1PF/<process_name>_<tag>_v<N>/<tag>_v<N>/...
```
The script checks the full LFN length before submitting and warns if it exceeds 255 characters.