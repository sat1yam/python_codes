#!/usr/bin/env python3
import os, subprocess

result = subprocess.run(["df", "-h"], capture_output=True, text=True)
print("Disk space usage:\n" + result.stdout)
