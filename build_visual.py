#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 14:57:55 2026

@author: Group03
"""

#import html

#%% Create basic oval and rectangular shapes
# https://www.youtube.com/watch?v=5qXZqxmHty0&t=138s
# Create clickable boxes
# https://www.w3schools.com/tags/ev_onclick.asp

html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Page Title</title>
    <style>
        .oval {
            position: absolute;
            width: 400px;
            height: 500px;
            border-radius: 50%;
            text-align: center;
            padding-top: 15px;
        }
        
        .so {
            left: 200px;
            background-color: #c4d3eb80;
        }
        
        .vo {
            left: 480px;
            background-color: #a892b880;
        }
        
        .do {
            left: 760px;
            background-color: #f2bbda80;
        }
        
        .rectangle {
            position: absolute;
            width: 1175px;
            height: 75px;
            border: 1px solid black;
            align-content: center;
            padding-left: 15px;
            }
        
        .mindset {
            left: 20px;
            top: 165px;
            }
        
        .data {
            left: 20px;
            top: 245px;
            }
        
        .time {
            left: 20px;
            top: 325px;
            }
        
        .uncertainty {
            left: 20px;
            top: 405px;
            }
        
        .financial {
            left: 20px;
            top: 485px;
            }
        
        .box {
            position: absolute;
            width: 110px;
            background-color: white;
            border: 1px solid #888;
            padding: 5px;
            font-size: 12px;
            cursor: pointer;
        }
        
    </style>
</head>
<body>

<h1>Framework</h1>
<p>Time dependent version</p>

<div class="oval so">SO</div>
<div class="oval vo">VO</div>
<div class="oval do">DO</div>

<div class="rectangle mindset">Mindset</div>
<div class="rectangle data">Data & Knowledge gap</div>
<div class="rectangle time">Time & Process</div>
<div class="rectangle uncertainty">Uncertainty</div>
<div class="rectangle financial">Financial</div>

<button class="box" style="left: 220px; top: 180px;" onclick="alert('This box contains an explanation of the problem, a potential solution, a possible internal routing, and a potential link to the CLD.')">Low client ambition</button>
<div class="box" style="left: 260px; top: 180px;">Risk averse client</div>
<div class="box" style="left: 300px; top: 180px;">Consultant waiting for client demand</div>
<div class="box" style="left: 340px; top: 180px;">Lack of shared project vision</div>

<div class="box" style="left: 220px; top: 255px;">Generic data bias</div>
<div class="box" style="left: 300px; top: 255px;">Whole building data dependencies</div>
<div class="box" style="left: 380px; top: 255px;">Conflicting sustainability definitions</div>
<div class="box" style="left: 440px; top: 255px;">Lack of reference project data</div>
<div class="box" style="left: 500px; top: 255px;">Tool infamiliarity</div>
<div class="box" style="left: 560px; top: 255px;">Lack of reliable data</div>
<div class="box" style="left: 620px; top: 255px;">No automatisation of calculations</div>
<div class="box" style="left: 680px; top: 255px;">Non-standardised metrics</div>

<div class="box" style="left: 760px; top: 335px;">Lack of time for iterations</div>
<div class="box" style="left: 900px; top: 335px;">Habit of calculations in DO</div>

<div class="box" style="left: 220px; top: 415px;">Grid connection uncertainty</div>
<div class="box" style="left: 380px; top: 415px;">Energy price uncertainty</div>

<div class="box" style="left: 220px; top: 495px;">Worries about profitability</div>
<div class="box" style="left: 380px; top: 495px;">Client focus on CapEx</div>

</body>
</html>
"""

#%% Problems





#%% Empty website template



#%% Saving template at website

with open("index.html", "w", encoding="utf-8") as file:
    file.write(html_template)