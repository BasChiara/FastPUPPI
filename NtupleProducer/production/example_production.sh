OUTDIR=/store/group/phys_bphys/cbasile/BsTauTau-L1Scouting/mc_PFcTkLep/ # always relative to /eos/cms
CONFIG=../python/runInputs140X.py
EXECUTABLE=toexecute.sh

# -- SIGNAL --
# BsTauTau3pi3pi
python3 submitterCRAB.py --config $CONFIG --executable $EXECUTABLE --dataset="/BsToTauTau_3Pi_SoftQCDnonD_TuneCP5_14TeV-pythia8-evtgen/Phase2Spring24DIGIRECOMiniAOD-PU200_AllTP_140X_mcRun4_realistic_v4-v1/GEN-SIM-DIGI-RAW-MINIAOD" --process_name BsTauTau3pi3pi --output_dir $OUTDIR --tag Spring24 -v 4 -n 10

# BsTauTau3piMu
python3 submitterCRAB.py --config $CONFIG --executable $EXECUTABLE --filelist data/filelist_BsTauTau3piMu_private_vall.txt --process_name BsTauTau3piMu --output_dir $OUTDIR -v all -n 10

# BsTauTau3piEl
python3 submitterCRAB.py --config $CONFIG --executable $EXECUTABLE --filelist data/filelist_BsTauTau3piEl_private_vall.txt --process_name BsTauTau3piEl --output_dir $OUTDIR -v all -n 10

# -- BACKGROUND --
# MinBias
python3 submitterCRAB.py --config $CONFIG --executable $EXECUTABLE --dataset="/MinBias_TuneCP5_14TeV-pythia8/Phase2Spring24DIGIRECOMiniAOD-PU200ALCA_140X_mcRun4_realistic_v4-v2/GEN-SIM-DIGI-RAW-MINIAOD" --process_name MinBias --output_dir $OUTDIR --tag Spring24 -v 4 -N 2000 -n 10
