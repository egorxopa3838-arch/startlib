import shlex
import subprocess
def start(name):
    subprocess.run(shlex.split(name))