# Databricks notebook source
import json, os
info = {"marker": "VOL7_B2_SSRF-05_JOB_NOTEBOOK_RAN", "uid": os.getuid(), "cwd": os.getcwd()}
try:
    info["cwd_files"] = sorted(os.listdir("."))[:50]
except Exception as e:
    info["cwd_files"] = "ERR:" + repr(e)
for name in ["payload.bin", "sub_marker.txt", "sub/sub_marker.txt", ".lfsconfig", ".gitmodules"]:
    try:
        info[name] = open(name, encoding="utf-8", errors="replace").read()[:800]
    except Exception as e:
        info[name] = "ABSENT:" + type(e).__name__
info["sub_exists"] = os.path.exists("sub")
info["sub_listing"] = os.listdir("sub") if os.path.isdir("sub") else None
dbutils.notebook.exit(json.dumps(info))
