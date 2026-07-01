import FWCore.ParameterSet.Config as cms

from FastPUPPI.NtupleProducer.runPerformanceNTupleTKlep import *


# TK candidates
addTkMu()
#addTkEG() # FIXME : pick the correct version of CMSSW
# PF candidates
saveCands()
# GEN
saveGenTauCands()
#saveGenCands()
# vertices
addVertexes()

process.maxEvents.input = cms.untracked.int32(-1)
process.source.fileNames = cms.untracked.vstring('file:inputs140X.root')
process.outnano.fileName = cms.untracked.string('perfNano.root')

