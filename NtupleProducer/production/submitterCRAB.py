import CRABClient
from CRABClient.UserUtilities import config, ClientException
import yaml
import datetime
from fnmatch import fnmatch
import argparse

import os, sys

def check_lfn_length(base, primary, tagname, sample_filename, njobs):
        # mimic CRAB's own LFN construction to catch a length problem BEFORE submitting
        max_counter = str(4 * (njobs // 1000 + 1)).zfill(4)  # rough worst-case job-counter folder
        example = os.path.join(base, primary, tagname, '260101_000000', max_counter, sample_filename)
        status = "WARNING: exceeds 255 chars!" if len(example) > 255 else "OK"
        print(f"[LFN length check] {len(example)} chars ({status})\n  {example}")

if __name__ == '__main__':
    from CRABAPI.RawCommand import crabCommand
    from CRABClient.ClientExceptions import ClientException
    from http.client import HTTPException
    from multiprocessing import Process

    parser = argparse.ArgumentParser(description='CRAB configuration for tau3mu production')
    parser.add_argument('--config', 
                        type=str, required=True,
                        help='path to the TP skimmer configuration file'
                        )
    parser.add_argument('-e', '--executable', 
                        type=str, required=True,
                        help='path to the .sh file with the chain commands'
                        )
    parser.add_argument('--filelist',
                        type=str, required=False,
                        help='input filelist, one file per row'
                        )
    parser.add_argument('--dataset',
                        type=str, required=False,
                        help='central dataset name'
                        )
    parser.add_argument('--process_name',
                        type=str, default='BsTauTau3piMu',
                        help='process to simulate - default is BsTauTau3piMu'
                        )
    parser.add_argument('--campaign',
                        default='Phase2-PU200',
                        help='campaign for the production'
                        )
    parser.add_argument('-o', '--output_dir', 
                        default = '/store/group/phys_bphys/cbasile/BsTauTau-L1Scouting/summer26/mc/', 
                        help = 'output directory for the jobs - without /eos/cms prefix'
                        )
    parser.add_argument('-t', '--tag',
                        type=str, default='',
                        help='tag for the production'
                        )
    parser.add_argument('-v', '--version',
                        type=str, default='0',
                        help='Version of the production'
                        )
    parser.add_argument('-N', '--totalUnits',
                        type=int, default=-1,
                        help='files processed by each job'
                        )
    parser.add_argument('-n', '--splitperjob',
                        type=int, default=1000,
                        help='files processed by each job'
                        ) 
    parser.add_argument('--dryrun',
                        action='store_true',
                        help='perform a dry run without submitting the task'
                        )
    args = parser.parse_args()

    dry_run_ = args.dryrun
    
    config_file     = args.config
    executable      = args.executable
    infilelist      = []
    cmsdataset      = None
    if args.filelist and args.dataset:
        print("[ERROR] specify either the filelist or the dataset. exit.")
        sys.exit(1)
    if args.filelist:
        print("---- running on list of files ----")
        with open(args.filelist) as f:
            infilelist = [line.strip() for line in f if line.strip()]
        if len(infilelist) == 0:
            print(f"[ERROR] no valide files found in {args.filelist}. exit.")
            sys.exit(1)
    if args.dataset:
        print("---- running on CMS dataset ----")
        cmsdataset = args.dataset



    process_name    = args.process_name
    tag             = args.tag
    campaign        = args.campaign
    step            = 'L1PFTkLep'
    production_tag  = datetime.date.today().strftime('%Y%b%d')
    version         = 'v'+str(args.version)

    unitsjob        = args.splitperjob
    totalunits      = args.totalUnits

    # NOTE: CRAB builds the *stored* output LFN as:
    #       outLFNDirBase / outputPrimaryDataset / outputDatasetTag / <timestamp> / <counter> / <filename>
    #
    # outLFNDirBase -> output_dir + work_area
    # outputPrimaryDataset / outputDatasetTag must stay SHORT: campaign/step/process info
    request_name    = '_'.join(filter(None, [process_name, tag, step, version]))
    work_area       = '_'.join(["crab", process_name, campaign, step])
    dataset_name    = '_'.join(filter(None, [process_name, tag, version]))
    dataset_tag     = '_'.join(filter(None, [tag, version]))


    # CRAB configuration 
    config = config()

    config.section_('General')
    config.General.requestName      = request_name
    config.General.workArea         = work_area 
    config.General.transferOutputs  = True
    config.General.transferLogs     = True

    config.section_('Data')
    config.Data.publication          = False
    config.Data.outLFNDirBase        = os.path.join(args.output_dir, config.General.workArea)  
    config.Data.outputDatasetTag     = dataset_tag
    config.Data.splitting            = 'FileBased'
    if infilelist: # run on filelist  
        config.Data.userInputFiles       = infilelist
        config.Data.totalUnits           = len(infilelist) if totalunits < 0 else totalunits
        config.Data.outputPrimaryDataset = dataset_name 
    elif cmsdataset : # run on existing dataset
        # chiara: check on DAS the DBS (no need for genfragments)
        config.Data.inputDBS            = 'global'
        #config.Data.inputDBS           = 'phys03'
        config.Data.inputDataset        = cmsdataset
        if (totalunits > 0) : config.Data.totalUnits          = totalunits
    config.Data.unitsPerJob         = unitsjob


    config.section_('JobType')
    config.JobType.pluginName   = 'Analysis'
    config.JobType.psetName     = config_file
    config.JobType.scriptExe    = executable
    config.JobType.inputFiles   = [ 
        os.environ['CMSSW_BASE'] +  '/src/FastPUPPI/NtupleProducer/test/test_runPerformanceNtupleTkLep_cfg.py'
    ]
    config.JobType.allowUndistributedCMSSW = True
    config.JobType.disableAutomaticOutputCollection = True
    config.JobType.outputFiles = ['perfNano.root']
    config.JobType.numCores = 4
    config.JobType.maxMemoryMB = 10000 # MAX 2500*numCores

    config.section_('User')

    config.section_('Site')
    config.Site.storageSite = 'T2_CH_CERN'
    if infilelist:
        config.Site.whitelist = ['T2_CH_CERN']

    # check output lenght < 255 character limits
    check_lfn_length(
        config.Data.outLFNDirBase,
        dataset_name,
        dataset_tag,
        config.JobType.outputFiles[0],
        max(1, totalunits // unitsjob)
    )

    def submit(config):
      try:
          print(config)
          if not dry_run_: crabCommand('submit', config = config)
      except HTTPException as hte:
          print("Failed submitting task:",hte.headers)
      except ClientException as cle:
          print("Failed submitting task:",cle)


    submit(config)
