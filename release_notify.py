#!/usr/bin/env python3
"""Notify Slack or Discord on new releases"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Notify Slack or Discord on new releases")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("release-notify v0.1.0");return
 print(f"[13:12] release-notify ready")
if __name__=="__main__":main()
