EOSDIR=/eos/cms/store/group/phys_bphys/cbasile/BsTauTau-L1Scouting/summer26/mc/BsTauTau3piMu_Phase2-PU200_GS-DIGIRAW-MINIAOD

TAG=private
VV=1

OLD_PRIMARY="$EOSDIR/BsTauTau3piMu_${TAG}_TuneCP5_nDQCD_14TeV_pythia8_Phase2-PU200_GS-DIGIRAW-MINIAOD_v${VV}"
NEW_PRIMARY="$EOSDIR/BsTauTau3piMu_${TAG}_v${VV}"

OLD_TAG_SUB="BsTauTau3piMu_${TAG}_Phase2-PU200_GS-DIGIRAW-MINIAOD_v${VV}"
NEW_TAG_SUB="${TAG}_v${VV}"

# 1. Sanity check BEFORE touching anything - record what's there
echo "------ TEST EXISTING DIRECTORY -------"
eos find -f "$OLD_PRIMARY" | wc -l
eos du -h "$OLD_PRIMARY"
echo " "

# 2. Rename the primary-dataset folder (metadata-only, instant, safe)
echo "------ RENAMING -------"
eos mv "$OLD_PRIMARY" "$NEW_PRIMARY"

# 3. Rename the inner dataset-tag folder to its short form too
eos mv "$NEW_PRIMARY/$OLD_TAG_SUB" "$NEW_PRIMARY/$NEW_TAG_SUB"
echo " "

# 4. Verify nothing was lost - counts/size should match step 1
echo "------ VERIFY -------"
eos find -f "$NEW_PRIMARY/$NEW_TAG_SUB" | wc -l
eos du -h "$NEW_PRIMARY/$NEW_TAG_SUB"
echo " "
