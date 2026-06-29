import FWCore.ParameterSet.Config as cms

from FastPUPPI.NtupleProducer.runPerformanceNTupleTKlep import *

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

# TK candidates
addTkMu()
#addTkEG() - for the moment
# PF candidates
saveCands()
saveGenCands()
# vertices
addVertexes()

process.maxEvents.input = cms.untracked.int32(100)
process.source.fileNames = cms.untracked.vstring('file:inputs140X.root')
process.outnano.fileName = cms.untracked.string('perfNano.root')

