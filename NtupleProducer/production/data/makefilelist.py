"""
    Dump the list of .root files in a .txt file, one per line, for a given directory.
    Usage : 
        python makefilelist.py <directory> <output_file>
    where <directory> is the path to the directory containing the .root files.
"""
import os, sys
import glob


if __name__ == "__main__":
    # parse command line arguments
    args = sys.argv[1:]
    if len(args) != 2:
        print(f"[ERROR] usage: {sys.argv[0]} <directory> <output_file>")
        sys.exit(1)
    # input directory
    #if not os.path.isdir(args[0]):
    #    print(f"[ERROR] {args[0]} is not a valid directory")
    #    sys.exit(1)
    files = glob.glob(os.path.join(args[0], "*.root"))
    # output file
    output_txt = args[1]
    if not os.path.splitext(output_txt)[1] == ".txt":
        print(f"[ERROR] output file must have a .txt extension")
        sys.exit(1)
    elif os.path.exists(output_txt):
        print(f"[ERROR] {output_txt} already exists. Please remove it or choose a different output file.")
        sys.exit(1)
    # dump the list
    with open(args[1], "w") as f:
        for file in files:
            f.write(file.removeprefix("/eos/cms") + "\n")
    
    print(f"[INFO] dumped {len(files)} .root files from {args[0]} to {output_txt}")