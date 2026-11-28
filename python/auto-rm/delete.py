import os
from sys import exit
import argparse
from time import sleep as sl

parse = argparse.ArgumentParser(description="all files")
parse.add_argument("-a", "--all", action="store_true", help="selects all the files in the current directory")
parse.add_argument("-d", "--dryrun", action="store_true", help="Fake it")
args = parse.parse_args()

# Show you how it works
if args.dryrun:
    try:
        check = float(input("Please input desired speed: "))
        files = [f for f in os.listdir() if os.path.isfile(f)]
        for i in files:
            sl(check)
            print(f"Fake Deleting {i}")
        print("All files succesfully fake-deleted!")
        exit(0)

    except ValueError:
        print("Not a number or is negative")
        exit(1)
    except KeyboardInterrupt:
        print("Interrupted an input")
        exit(1)
    except FileNotFoundError:
        print("File Not found")
        exit(1)
    except OverflowError:
        print("Not allowed")
    exit(1)

# All selector to delete all files
if args.all:
    try:
        files = [f for f in os.listdir() if os.path.isfile(f)]
        print(f"All files to get deleted: {files}")

        print("Please input y for yes and n or anything but the letter y for no.")
        check = input("Are you sure of this decision to delete all files? ")
        if check == "y":
            print("okay")
        else:
            exit(0)

        speed = float(input("Please input your set deletion speed: ")) # Speed for how fast you want it to be deleted at
        for file in files:
            sl(speed)
            print(f"Removing {file}")
            os.remove(file)

        print("All files removed or there were no files")
        exit(0)
    except ValueError:
        print("Not a number or is a negative")
        exit(1)
    except IsADirectoryError:
        print("Is a directory")
        exit(1)
    except PermissionError:
        print("No permission to delete")
        exit(1)
    except KeyboardInterrupt:
        print("Interrupted an input")
        exit(1)
    except FileNotFoundError:
        print("File Not Found")
        exit(1)
    except OverflowError:
        print("Not allowed")
        exit(1)

try:
    delete = input("please input files to delete: ") # if no all argument

    if os.path.isfile(delete):
        os.remove(delete)
        print(f"deleted {delete}")
    else:
        print("file not found or is directory")
        exit(1)

except PermissionError:
    print("No permission to delete")
    exit(1)
except KeyboardInterrupt:
    print("Interrupted an input")
    exit(1)
except FileNotFoundError:
    print("File not found")
    exit(1)
