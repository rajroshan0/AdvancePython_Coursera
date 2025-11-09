#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 14:52:52 2025

@author: rajroshan
"""

varfile = input("what is the file name to read :")
varNum = 0
with open(varfile, "r") as i:
    
	for varline in i:
        
		varword = varline.split()
        
		varNum += len(varword)
	print("No of word is " )
	print(varNum)