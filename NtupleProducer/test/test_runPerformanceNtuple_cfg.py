import FWCore.ParameterSet.Config as cms

from FastPUPPI.NtupleProducer.runPerformanceNTuple import *

#noResp();
#addGenLep([11,22]);
#addTkEG(); # done
#addHGCalTPs() # done
#addStaEG() # done
#noResp()
#addDecodedTk(); # done
#addEGCrystalClusters(); # done
## addSeededConeJets(); # done
#addTkJets();
#addStaMu();
#addPFLep();

# PF candidates
saveCands()
saveGenCands()

process.maxEvents.input = cms.untracked.int32(100)
process.source.fileNames = cms.untracked.vstring('file:inputs140X.root')
process.outnano.fileName = cms.untracked.string('perfNano.root')

