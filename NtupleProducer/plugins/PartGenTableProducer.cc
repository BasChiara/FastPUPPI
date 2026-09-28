// user include files
#include "FWCore/Framework/interface/Frameworkfwd.h"
#include "FWCore/Framework/interface/global/EDProducer.h"

#include "FWCore/Framework/interface/Event.h"
#include "DataFormats/Common/interface/Handle.h"
#include "DataFormats/Common/interface/View.h"

#include "DataFormats/HepMCCandidate/interface/GenParticle.h"

#include "DataFormats/Math/interface/deltaR.h"

#include "FWCore/ParameterSet/interface/ParameterSet.h"
#include "FWCore/Utilities/interface/InputTag.h"

#include "DataFormats/NanoAOD/interface/FlatTable.h"

#include "CommonTools/Utils/interface/StringCutObjectSelector.h"
#include "CommonTools/Utils/interface/StringObjectFunction.h"

#include "L1Trigger/Phase2L1ParticleFlow/interface/L1TPFUtils.h"

#include <algorithm>

class PartGenTableProducer : public edm::global::EDProducer<>  {
    public:
        explicit PartGenTableProducer(const edm::ParameterSet&);
        ~PartGenTableProducer();

    private:
        virtual void produce(edm::StreamID id, edm::Event& iEvent, const edm::EventSetup& iSetup) const override;


        std::string name_;
        edm::EDGetTokenT<std::vector<reco::GenParticle>> genparticles_;
        StringCutObjectSelector<reco::GenParticle> sel_;
        int part_pdgId_;
        int mother_pdgId_;

};

PartGenTableProducer::PartGenTableProducer(const edm::ParameterSet& iConfig) :
    name_(iConfig.getParameter<std::string>("name")),
    genparticles_(consumes<std::vector<reco::GenParticle>>(iConfig.getParameter<edm::InputTag>("src"))),
    sel_(iConfig.getParameter<std::string>("cut"), true),
    part_pdgId_(iConfig.getParameter<int>("part_pdgId")),
    mother_pdgId_(iConfig.getParameter<int>("mother_pdgId"))
{
    produces<nanoaod::FlatTable>();        // main particle table
    produces<nanoaod::FlatTable>("dau");   // daughter table

}

PartGenTableProducer::~PartGenTableProducer() { }

// ------------ method called for each event  ------------
    void
PartGenTableProducer::produce(edm::StreamID id, edm::Event& iEvent, const edm::EventSetup& iSetup) const
{
    edm::Handle<std::vector<reco::GenParticle>> genparticles;
    iEvent.getByToken(genparticles_, genparticles);

    std::vector<const reco::GenParticle *> selected;

    // one entry per target-particle    
    std::vector<float> mum_pdgid, mum_pt, mum_eta, mum_phi, mum_z0; // mother
    std::vector<float> pdgid, pt, eta, phi, z0;  // target patticle
    std::vector<int> ndau;
    // one entry per daughter flattened over all target particle
    std::vector<float> dau_pdgid, dau_pt, dau_eta, dau_phi, dau_z0; // daughter(s)
    std::vector<int> dau_mumIdx;
    
    unsigned int ncands = 0;
    unsigned int ndaus  = 0;
    
    // select only tau candidates and create table
    for (const reco::GenParticle &gen : *genparticles){
        if (!sel_(gen)) continue;
        // mother
        const reco::Candidate* mother = gen.mother(0);
        if (mother == nullptr) continue;
        if (!((std::abs(gen.pdgId()) == part_pdgId_) && (std::abs(mother->pdgId()) == mother_pdgId_))) continue;

        ncands++;
   
        mum_pdgid.push_back(mother->pdgId());
        mum_pt.push_back(mother->pt());
        mum_eta.push_back(mother->eta());
        mum_phi.push_back(mother->phi());
        mum_z0.push_back(mother->vz());

        pdgid.push_back(gen.pdgId());
        pt.push_back(gen.pt());
        eta.push_back(gen.eta());
        phi.push_back(gen.phi());
        z0.push_back(mother->vz());

        ndau.push_back(gen.numberOfDaughters());
        for (unsigned int idau = 0; idau < gen.numberOfDaughters(); idau++) {
            const reco::Candidate* dau = gen.daughter(idau);
            if (dau == nullptr) continue;

            dau_pdgid.push_back(dau->pdgId());
            dau_pt.push_back(dau->pt());
            dau_eta.push_back(dau->eta());
            dau_phi.push_back(dau->phi());
            dau_z0.push_back(dau->vz());
            dau_mumIdx.push_back(ncands-1);
            ndaus++;
        }
        
    }

    // main table
    auto partTab = std::make_unique<nanoaod::FlatTable>(ncands, name_, false, false);
    partTab->addColumn<int>("mum_pdgid",  mum_pdgid,  "");
    partTab->addColumn<float>("mum_pt",     mum_pt,     "");
    partTab->addColumn<float>("mum_eta",    mum_eta,    "");
    partTab->addColumn<float>("mum_phi",    mum_phi,    "");
    partTab->addColumn<float>("mum_z0",     mum_z0,     "");
    
    partTab->addColumn<int>("pdgid",      pdgid,      "");
    partTab->addColumn<float>("pt",         pt,         "");
    partTab->addColumn<float>("eta",        eta,        "");
    partTab->addColumn<float>("phi",        phi,        "");
    partTab->addColumn<float>("z0",         z0,         "");
    partTab->addColumn<int>("ndau",       ndau,       "");

    // daughter table
    auto dauTab = std::make_unique<nanoaod::FlatTable>(ndaus, name_ + "_dau", false, false);
    dauTab->addColumn<int>("pdgid",      dau_pdgid,      "");
    dauTab->addColumn<float>("pt",         dau_pt,         "");
    dauTab->addColumn<float>("eta",        dau_eta,        "");
    dauTab->addColumn<float>("phi",        dau_phi,        "");
    dauTab->addColumn<float>("z0",         dau_z0,         "");
    dauTab->addColumn<int>("mumIdx",     dau_mumIdx,     "");


    // save to the event branches
    iEvent.put(std::move(partTab));
    iEvent.put(std::move(dauTab), "dau");

   
}

//define this as a plug-in
#include "FWCore/Framework/interface/MakerMacros.h"
DEFINE_FWK_MODULE(PartGenTableProducer);
