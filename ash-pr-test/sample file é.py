import subprocess
import sys

# Deliberately unsafe sample, only to exercise the scan. Never run it.
subprocess.call("echo " + sys.argv[1], shell=True)
