#!/usr/bin/env python3

from Configurables import MarlinProcessorWrapper

MyAdd4MomCovMatrixCharged = MarlinProcessorWrapper("MyAdd4MomCovMatrixCharged")
MyAdd4MomCovMatrixCharged.ProcessorType = "Add4MomCovMatrixCharged"
MyAdd4MomCovMatrixCharged.Parameters = {"InputPandoraPFOsCollection": ["PandoraPFOs"]}

MyAddClusterProperties = MarlinProcessorWrapper("MyAddClusterProperties")
MyAddClusterProperties.ProcessorType = "AddClusterProperties"
MyAddClusterProperties.Parameters = {
    "ClusterCollection": ["PandoraClusters"],
    "PFOCollectionName": ["PandoraPFOs"],
}

MyComputeShowerShapesProcessor = MarlinProcessorWrapper("MyComputeShowerShapesProcessor")
MyComputeShowerShapesProcessor.ProcessorType = "ComputeShowerShapesProcessor"
MyComputeShowerShapesProcessor.Parameters = {
    "ClusterCollectionName": ["PandoraClusters"],
    "Debug": ["0"],
    "MoliereRadius_Ecal": ["9.00"],
    "MoliereRadius_Hcal": ["17.19"],
    "PFOCollection": ["PandoraPFOs"],
    "RadiationLength_Ecal": ["3.50"],
    "RadiationLength_Hcal": ["17.57"],
}

MyphotonCorrectionProcessor = MarlinProcessorWrapper("MyphotonCorrectionProcessor")
MyphotonCorrectionProcessor.ProcessorType = "photonCorrectionProcessor"
MyphotonCorrectionProcessor.Parameters = {
    "energyCor_Linearise": ["0.987", "0.01426"],
    "energyCorr_barrelPhi": [
        "0.412249",
        "0.0142289",
        "-0.0933687",
        "0.01345",
        "0.0408156",
    ],
    "energyCorr_costh": [
        "-0.09",
        "0.",
        "0.235",
        "0.007256",
        "-0.0369648",
        "0.",
        "0.588",
        "0.0121604",
        "-0.0422968",
        "0.774",
        "0.009",
        "1.002",
    ],
    "energyCorr_endcap": ["-0.025", "855.", "23.", "-0.07", "1489.", "18."],
    "inputCollection": ["PandoraPFOs"],
    "modifyPFOdirection": [CONSTANTS["ApplyPhotonPFOCorrections"]],
    "modifyPFOenergies": [CONSTANTS["ApplyPhotonPFOCorrections"]],
    "nominalEnergy": ["200"],
    "phiCorr_barrel": [
        "2.36517e-05",
        "1.32090e-04",
        "-3.86883e+00",
        "-1.67809e-01",
        "2.28614e-05",
        "6.03495e-05",
        "0.419",
        "0.00728",
        "0.025",
        "0.00",
        "2.86667e-05",
        "2.49371e-05",
        "-7.71684e-06",
        "-1.48118e-05",
        "-5.63786e-06",
        "-9.38376e-06",
        "-4.96296e-06",
        "2.91262e-06",
    ],
    "thetaCorr_barrel": ["-0.000166568", "-7.119e-05", "0.000223618", "-3.95915e-05"],
    "thetaCorr_endcap": [
        "0.000129478",
        "-3.73863e-05",
        "-0.000847783",
        "0.000153646",
        "0.000806605",
        "-0.000132608",
    ],
    "validationPlots": ["false"],
}

MyPi0Finder = MarlinProcessorWrapper("MyPi0Finder")
MyPi0Finder.ProcessorType = "GammaGammaCandidateFinder"
MyPi0Finder.Parameters = {
    "GammaGammaResonanceMass": ["0.1349766"],
    "GammaGammaResonanceName": ["Pi0"],
    "GammaMomentumCut": ["0.5"],
    "InputParticleCollectionName": ["PandoraPFOs"],
    "MaxDeltaMgg": ["0.04"],
    "OutputParticleCollectionName": ["GammaGammaCandidatePi0s"],
    "Printing": ["0"],
}

MyEtaFinder = MarlinProcessorWrapper("MyEtaFinder")
MyEtaFinder.ProcessorType = "GammaGammaCandidateFinder"
MyEtaFinder.Parameters = {
    "GammaGammaResonanceMass": ["0.547862"],
    "GammaGammaResonanceName": ["Eta"],
    "GammaMomentumCut": ["1.0"],
    "InputParticleCollectionName": ["PandoraPFOs"],
    "MaxDeltaMgg": ["0.14"],
    "OutputParticleCollectionName": ["GammaGammaCandidateEtas"],
    "Printing": ["0"],
}

MyEtaPrimeFinder = MarlinProcessorWrapper("MyEtaPrimeFinder")
MyEtaPrimeFinder.ProcessorType = "GammaGammaCandidateFinder"
MyEtaPrimeFinder.Parameters = {
    "GammaGammaResonanceMass": ["0.95778"],
    "GammaGammaResonanceName": ["EtaPrime"],
    "GammaMomentumCut": ["2.0"],
    "InputParticleCollectionName": ["PandoraPFOs"],
    "MaxDeltaMgg": ["0.19"],
    "OutputParticleCollectionName": ["GammaGammaCandidateEtaPrimes"],
    "Printing": ["0"],
}

MyGammaGammaSolutionFinder = MarlinProcessorWrapper("MyGammaGammaSolutionFinder")
MyGammaGammaSolutionFinder.ProcessorType = "GammaGammaSolutionFinder"
MyGammaGammaSolutionFinder.Parameters = {
    "InputParticleCollectionName1": ["GammaGammaCandidatePi0s"],
    "InputParticleCollectionName2": ["GammaGammaCandidateEtas"],
    "InputParticleCollectionName3": ["GammaGammaCandidateEtaPrimes"],
    "OutputParticleCollectionName": ["GammaGammaParticles"],
    "Printing": ["0"],
}

MyDistilledPFOCreator = MarlinProcessorWrapper("MyDistilledPFOCreator")
MyDistilledPFOCreator.ProcessorType = "DistilledPFOCreator"
MyDistilledPFOCreator.Parameters = {
    "InputParticleCollectionName1": ["PandoraPFOs"],
    "InputParticleCollectionName2": ["GammaGammaParticles"],
    "OutputParticleCollectionName": ["DistilledPFOs"],
    "Printing": ["0"],
}

MyLikelihoodPID = MarlinProcessorWrapper("MyLikelihoodPID")
MyLikelihoodPID.ProcessorType = "LikelihoodPIDProcessor"
# fmt: off
likelihood_pid_cost_matrix = [
    "1.0e-50", "1.0", "1.5", "1.0", "1.5",
    "1.0", "1.0e-50", "3.0", "1.0", "1.0",
    "1.0", "1.0", "1.0e-50", "1.0", "3.0",
    "1.0", "1.0", "4.0", "1.0e-50", "2.0",
    "1.0", "1.0", "5.0", "1.0", "1.0e-50",
]
# fmt: on
MyLikelihoodPID.Parameters = {
    "CostMatrix": likelihood_pid_cost_matrix,
    "Debug": ["0"],
    "EnergyBoundaries": ["0", "1.0e+07"],
    "FilePDFName": [CONSTANTS["PidPDFFile"]],
    "FileWeightFormupiSeparationName": [CONSTANTS["PidWeightFiles"]],
    "RecoParticleCollection": ["PandoraPFOs"],
    "UseBayesian": ["2"],
    "UseLowMomentumMuPiSeparation": ["true"],
    "dEdxErrorFactor": [CONSTANTS["dEdXErrorFactor"]],
    "dEdxNormalization": ["1.350e-7"],
    "dEdxParameter_electron": [
        "-1.28883368e-02",
        "2.72959919e+01",
        "1.10560871e+01",
        "-1.74534200e+00",
        "-9.84887586e-07",
    ],
    "dEdxParameter_kaon": [
        "7.52235689e-02",
        "1.59710415e+04",
        "1.79625604e+06",
        "3.15315795e-01",
        "2.30414997e-04",
    ],
    "dEdxParameter_muon": [
        "6.49143971e-02",
        "1.55775592e+03",
        "9.31848047e+08",
        "2.32201725e-01",
        "2.50492066e-04",
    ],
    "dEdxParameter_pion": [
        "6.54955215e-02",
        "8.26239081e+06",
        "1.92933904e+05",
        "2.52743206e-01",
        "2.26657525e-04",
    ],
    "dEdxParameter_proton": [
        "7.92251260e-02",
        "6.38129720e+04",
        "3.82995071e+04",
        "2.80793601e-01",
        "7.14371743e-04",
    ],
}

# ---------------------------------------------------------------------------
# Track truth linking
# ---------------------------------------------------------------------------
_TRACK_TRUTH_LINK_SHARED_PARAMS = {
    "MCParticleCollection": ["MCParticle"],
    "ClusterCollection": ["PandoraClusters"],
    "RecoParticleCollection": ["PandoraPFOs"],
    "FullRecoRelation": ["true"],
    "KeepDaughtersPDG": ["22", "111", "310", "13", "211", "321"],
    "SimTrackerHitCollections": [
        #         "VXDCollection",
        #         "SITCollection",
        #         "FTD_PIXELCollection",
        #         "FTD_STRIPCollection",
        "VertexBarrelCollection",
        "VertexEndcapCollection",
        "InnerTrackerBarrelCollection",
        "InnerTrackerEndcapCollection",
        "TPCCollection",
        "SETCollection",
    ],
    "TrackerHitsRelInputCollections": [
        #        "VXDTrackerHitRelations",
        #        "SITTrackerHitRelations",
        #        "FTDPixelTrackerHitRelations",
        #        "FTDSpacePointRelations",
        "VertexBarrelTrackerHitRelations",
        "VertexEndcapTrackerHitRelations",
        "InnerTrackerBarrelHitRelations",
        "InnerTrackerEndcapHitRelations",
        "TPCTrackerHitRelations",
        "SETSpacePointRelations",
    ],
    "SimCaloHitCollections": [
        # "BeamCalCollection",
        # "LHCalCollection",
        "LumiCalCollection",
        CONSTANTS["ECalSimHitCollections"],
        CONSTANTS["HCalSimHitCollections"],
        "YokeBarrelCollection",
        "YokeEndcapsCollection",
    ],
    "SimCalorimeterHitRelationNames": [
        "EcalBarrelRelationsSimRec",
        "EcalEndcapRingRelationsSimRec",
        "EcalEndcapsRelationsSimRec",
        "HcalBarrelRelationsSimRec",
        "HcalEndcapRingRelationsSimRec",
        "HcalEndcapsRelationsSimRec",
        # "RelationLHcalHit",
        "RelationMuonHit",
        "RelationLcalHit",
        # "RelationBCalHit",
    ],
    "UseTrackerHitRelations": ["true"],
    "UsingParticleGun": [str(using_particle_gun).lower()],
}

# Track collections to truth-link: MarlinTrkTracks always, plus the
# Silicon-TPC merged & refitted track collections from TrackMerging_FCCee.py
# (Greedy and Ambiguous variants) when --trackMerge is set.
TRACK_TRUTH_LINK_COLLECTIONS = [
    "MarlinTrkTracks",
    "SiTracksCT",
    "ClupatraSETTracks",
]

RecoMCTruthLinkers = []
for track_collection in TRACK_TRUTH_LINK_COLLECTIONS:
    is_primary = track_collection == "MarlinTrkTracks"

    linker = MarlinProcessorWrapper(f"MyRecoMCTruthLinker{track_collection}")
    linker.ProcessorType = "RecoMCTruthLinker"
    linker.Parameters = _TRACK_TRUTH_LINK_SHARED_PARAMS | {
        # track-coll-level: defined once per track-coll
        "TrackCollection": [track_collection],
        "TrackMCTruthLinkName": [f"{track_collection}MCTruthLink"],
        "MCTruthTrackLinkName": [f"MCTruth{track_collection}Link"],
        # event-level colls: only defined once per event
        "RecoMCTruthLinkName": ["RecoMCTruthLink"] if is_primary else [""],
        "MCTruthRecoLinkName": ["MCTruthRecoLink"] if is_primary else [""],
        "MCParticlesSkimmedName": ["MCParticlesSkimmed"] if is_primary else [""],
        "ClusterMCTruthLinkName": ["ClusterMCTruthLink"] if is_primary else [""],
        "MCTruthClusterLinkName": ["MCTruthClusterLink"] if is_primary else [""],
        "CalohitMCTruthLinkName": ["CalohitMCTruthLink"] if is_primary else [""],
    }
    RecoMCTruthLinkers.append(linker)

VertexFinder = MarlinProcessorWrapper("VertexFinder")
VertexFinder.ProcessorType = "LcfiplusProcessor"
VertexFinder.Parameters = {
    "Algorithms": ["PrimaryVertexFinder", "BuildUpVertex"],
    "BeamSizeX": [cms_energy_config["BeamSizeX"]],
    "BeamSizeY": [cms_energy_config["BeamSizeY"]],
    "BeamSizeZ": [cms_energy_config["BeamSizeZ"]],
    "BuildUpVertex.AssocIPTracks": ["1"],
    "BuildUpVertex.AssocIPTracksChi2RatioSecToPri": ["2.0"],
    "BuildUpVertex.AssocIPTracksMinDist": ["0."],
    "BuildUpVertex.MassThreshold": ["10."],
    "BuildUpVertex.MaxChi2ForDistOrder": ["1.0"],
    "BuildUpVertex.MinDistFromIP": ["0.3"],
    "BuildUpVertex.PrimaryChi2Threshold": ["25."],
    "BuildUpVertex.SecondaryChi2Threshold": ["9."],
    "BuildUpVertex.TrackMaxD0": ["10."],
    "BuildUpVertex.TrackMaxD0Err": ["0.1"],
    "BuildUpVertex.TrackMaxZ0": ["20."],
    "BuildUpVertex.TrackMaxZ0Err": ["0.1"],
    "BuildUpVertex.TrackMinFtdHits": ["10000"],
    "BuildUpVertex.TrackMinPt": ["0.1"],
    "BuildUpVertex.TrackMinTpcHits": ["10000"],
    "BuildUpVertex.TrackMinVxdFtdHits": ["0"],
    "BuildUpVertex.TrackMinVxdHits": ["10000"],
    "BuildUpVertex.UseAVF": ["0"],
    "BuildUpVertex.UseV0Selection": ["1"],
    "BuildUpVertex.V0VertexCollectionName": ["BuildUpVertex_V0"],
    "BuildUpVertexCollectionName": ["BuildUpVertex"],
    "PFOCollection": ["PandoraPFOs"],
    "PrimaryVertexCollectionName": ["PrimaryVertex"],
    "PrimaryVertexFinder.BeamspotConstraint": [cms_energy_config["LCFIPlusBeamspotConstraint"]],
    "PrimaryVertexFinder.BeamspotSmearing": ["0"],
    "PrimaryVertexFinder.Chi2Threshold": ["25."],
    "PrimaryVertexFinder.TrackMaxD0": ["20."],
    "PrimaryVertexFinder.TrackMaxZ0": ["20."],
    "PrimaryVertexFinder.TrackMinVtxFtdHits": ["1"],
    "PrintEventNumber": ["0"],
    "ReadSubdetectorEnergies": ["1"],
    "TrackHitOrdering": ["1"],
    "UpdateVertexRPDaughters": ["1"],
}

TrackLengthProcessor = MarlinProcessorWrapper("TrackLengthProcessor")
TrackLengthProcessor.ProcessorType = "TrackLengthProcessor"
TrackLengthProcessor.Parameters = {"ReconstructedParticleCollection": ["PandoraPFOs"]}

TOF_processors = []
for res in [0, 10, 50, 100]:
    proc = MarlinProcessorWrapper(f"TOFEstimators{res}ps")
    proc.ProcessorType = "TOFEstimators"
    proc.Parameters = {
        "ExtrapolateToEcal": ["true"],
        "MaxEcalLayer": ["10"],
        "ReconstructedParticleCollection": ["PandoraPFOs"],
        "TimeResolution": [str(res)],
        "TofMethod": ["closest"],
    }
    TOF_processors.append(proc)

MyLeptonID = MarlinProcessorWrapper("LeptonID")
MyLeptonID.ProcessorType = "LeptonIDProcessor"
MyLeptonID.Parameters = {
    "BuildTree":  ["false"],
    "EvalMVA":    ["true"],
    "weightfile": ["HighLevelReco/PIDFiles/CPID/LeptonID_multi_jet_dEdx_800t_3d_cm50r50_BDTG.weights.xml"],
    "dEdxname":   ["dEdxPID"],
}

MyComprehensivePID = MarlinProcessorWrapper("ComprehensivePID")
MyComprehensivePID.ProcessorType = "ComprehensivePIDProcessor"
MyComprehensivePID.Parameters = {
    "PFOCollection": ["PandoraPFOs"],
    "RecoMCTruthLink": ["RecoMCTruthLink"],
    "modeExtract": ["true" ],
    "modeTrain"  : ["false"],
    "modeInfer"  : ["true"],
    "TTreeFileName": [""],
    "reffile": ["HighLevelReco/PIDFiles/CPID/Ref_singleP_16bins_conservative.txt","HighLevelReco/PIDFiles/CPID/Ref_2fZhad_18bins_conservative.txt"],
    "signalPDGs": ["11", "13", "211", "321", "2212"],
    "backgroundPDGs": [],
    "plotFolder": [""],
    "fileFormat": [".png"],
    "momMin": ["0.1"],
    "momMax": ["100"],
    "momLog": ["true"],
    "momNBins": ["12"],
    "cutD0": ["0"],
    "cutZ0": ["0"],
    "cutLamMin": ["0"],
    "cutLamMax": ["0"],
    "cutNTracksMin": ["1"],
    "cutNTracksMax": ["-1"],
    "inputAlgoSpecs": ["dEdx_RCD:dEdx_RCD", "TOF:TOF100", "Pandora", "LeptonID"],
    "TOF100.S": ["TOFEstimators100ps"],
    "dEdx_RCD.F": ["-1.28883368e-02", "2.72959919e+01", "1.10560871e+01","-1.74534200e+00","-9.84887586e-07",
                    "6.49143971e-02", "1.55775592e+03", "9.31848047e+08", "2.32201725e-01", "2.50492066e-04",
                    "6.54955215e-02", "8.26239081e+04", "1.92933904e+07", "2.52743206e-01", "2.26657525e-04",
                    "7.52235689e-02", "1.59710415e+04", "1.79625604e+06", "3.15315795e-01", "2.30414997e-04",
                    "7.92251260e-02", "6.38129720e+04", "3.82995071e+04", "2.80793601e-01", "7.14371743e-04",
                    "1"],
    "trainModelSpecs": ["TMVA_BDT_MC:CPID_singleP_16bins_cons", "TMVA_BDT_MC:CPID_2fZhad_18bins_cons"],
    "trainingObservables": [],
    "CPID_singleP_16bins_cons.S": ["!V:!Silent:Color:DrawProgressBar:Transformations=I;D;P;G,D:AnalysisType=multiclass",
                                   "SplitMode=Random:NormMode=NumEvents:!V",
                                   "!V:!H:NTrees=1000:BoostType=Grad:Shrinkage=0.10:UseBaggedBoost:BaggedSampleFraction=0.50:nCuts=30:MaxDepth=5",
                                   "dEdx_RCD_piDis>-900&&dEdx_RCD_kaDis>-900"],
    "CPID_2fZhad_18bins_cons.S": ["!V:!Silent:Color:DrawProgressBar:Transformations=I;D;P;G,D:AnalysisType=multiclass",
                                   "SplitMode=Random:NormMode=NumEvents:!V",
                                   "!V:!H:NTrees=1000:BoostType=Grad:Shrinkage=0.10:UseBaggedBoost:BaggedSampleFraction=0.50:nCuts=30:MaxDepth=5",
                                   "dEdx_RCD_piDis>-900&&dEdx_RCD_kaDis>-900"],
}

HighLevelReco_FCCeeSequence = [
    MyAdd4MomCovMatrixCharged,
    MyAddClusterProperties,
    MyComputeShowerShapesProcessor,
    MyphotonCorrectionProcessor,
    MyPi0Finder,
    MyEtaFinder,
    MyEtaPrimeFinder,
    MyGammaGammaSolutionFinder,
    MyDistilledPFOCreator,
    MyLikelihoodPID,
    *RecoMCTruthLinkers,
    VertexFinder,
    TrackLengthProcessor,
    *TOF_processors,
    MyLeptonID,
    MyComprehensivePID,
]
