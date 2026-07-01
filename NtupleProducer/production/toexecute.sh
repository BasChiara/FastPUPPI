#!/bin/bash
echo " "

echo " > ---- TP SKIMMER ----"
cmsRun -e -j FrameworkJobReport.xml PSet.py
echo "---- END TP SKIMMER ---- < "
ls -al
echo " "


echo " > ---- PF DUMPER ----"
cmsRun -e -j FrameworkJobReport.xml test_runPerformanceNtupleTKlep_cfg.py
echo "---- END GS step (print the dir content) ---- < "
ls -al
echo " "
