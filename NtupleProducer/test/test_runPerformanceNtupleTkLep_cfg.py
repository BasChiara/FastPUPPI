import FWCore.ParameterSet.Config as cms

from FastPUPPI.NtupleProducer.runPerformanceNTkLepTuple import *

# TK candidates
addTkMu()
addTkEG()
# PF candidates
saveCands()
# GEN
saveGenBsTauTauCands()
#saveGenCands()
# vertices
#addVertexes()

process.maxEvents.input = cms.untracked.int32(-1)
process.source.fileNames = cms.untracked.vstring('file:inputs140X.root')
process.outnano.fileName = cms.untracked.string('perfNano.root')