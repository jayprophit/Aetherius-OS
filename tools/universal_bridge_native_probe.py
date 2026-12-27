#!/usr/bin/env python3
"""Python-to-native C++ probe for absorbed Universal-Bridge protocol capabilities."""
import argparse, json, subprocess, sys, time
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument("--probe",required=True); ap.add_argument("--out",required=True); args=ap.parse_args()
# protocol ids from header: midi_2=5, usb_audio=7; direction: discovery=0,input=1,output=2,duplex=3; level: unavailable=0,declared=1,observed=2,qualified=3
cases=[((6,3,1,1,6,0),3,"qualified_discovery"),((6,2,1,0,6,1),2,"observed_input"),((6,2,1,0,6,2),0,"unavailable_output"),((8,1,1,1,8,3),1,"declared_duplex"),((6,3,1,1,8,0),0,"different_protocol_unavailable")]
payload="\n".join(" ".join(map(str,c[0])) for c in cases)+"\n"
p=subprocess.run([args.probe],input=payload,text=True,capture_output=True,timeout=30)
lines=[x.split() for x in p.stdout.strip().splitlines()]
checks={"native_exec_exit_zero":p.returncode==0,"case_count":len(lines)==len(cases),"results_match":all(lines[i][0]==str(c[1]) for i,c in enumerate(cases))} if len(lines)==len(cases) else {"native_exec_exit_zero":p.returncode==0,"case_count":False,"results_match":False}
report={"schema":"aetherius.universal-bridge-native-probe/v1","classification":"NATIVE_CPP17_EXECUTABLE_WITH_PYTHON_DRIVER","checks":checks,"ok":all(checks.values()),"cases":[{"expected":c[1],"actual":lines[i] if i<len(lines) else None} for i,c in enumerate(cases)],"stderr":p.stderr[:300],"at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())}
Path(args.out).write_text(json.dumps(report,indent=1,sort_keys=True)+"\n"); print(json.dumps({"ok":report["ok"],"checks":checks},sort_keys=True)); sys.exit(0 if report["ok"] else 1)
