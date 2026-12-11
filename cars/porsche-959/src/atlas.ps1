param([string]$OutputFile=(Join-Path $PSScriptRoot 'decals.png'))
# Decal atlas (2048 x 2048, transparent) for the Rothmans Porsche 959 Paris-Dakar, car 186.
# Every word is fitted to the exact rectangle livery.py maps it to, so graphics are unstretched.
Add-Type -AssemblyName System.Drawing
$b=New-Object Drawing.Bitmap 2048,2048
$g=[Drawing.Graphics]::FromImage($b);$g.SmoothingMode='AntiAlias';$g.Clear([Drawing.Color]::Transparent)
function ink($h){New-Object Drawing.SolidBrush ([Drawing.ColorTranslator]::FromHtml($h))}
function rect($x,$y,$w,$h,$c){$br=ink $c;$g.FillRectangle($br,$x,$y,$w,$h);$br.Dispose()}
function ellipse($x,$y,$w,$h,$c){$br=ink $c;$g.FillEllipse($br,$x,$y,$w,$h);$br.Dispose()}
function word($t,$x,$y,$w,$h,$c,$family='Arial',$style=1){
 $font=New-Object Drawing.FontFamily $family;$p=New-Object Drawing.Drawing2D.GraphicsPath
 $p.AddString($t,$font,[int]$style,100,[Drawing.PointF]::Empty,[Drawing.StringFormat]::GenericTypographic)
 $r=$p.GetBounds();$sx=$w/$r.Width;$sy=$h/$r.Height
 $m=New-Object Drawing.Drawing2D.Matrix ([single]$sx),0,0,([single]$sy),([single]($x-$r.X*$sx)),([single]($y-$r.Y*$sy))
 $p.Transform($m);$br=ink $c;$g.FillPath($br,$p);$br.Dispose();$p.Dispose();$m.Dispose();$font.Dispose()
}
$BLUE='#1f3f9a';$RED='#d3182a';$WHITE='#fffefa';$BLACK='#101214';$YEL='#f4c400'
# Door number panel (500 x 470): white plate, vsd (white on red) and NASA (blue on yellow) header, black 186.
rect 20 20 500 470 $WHITE
rect 20 20 250 110 $RED;word 'vsd' 52 36 186 74 $WHITE 'Arial Black' 0
rect 270 20 250 110 $YEL;word 'NASA' 290 32 210 58 $BLUE 'Arial Black' 0;word 'electronique' 300 96 150 20 $BLUE 'Arial' 0
word '186' 44 158 452 310 $BLACK 'Arial Narrow' 1
# Door stack in white on the blue.
word 'Rothmans' 20 540 800 150 $WHITE 'Arial' 1
word 'PORSCHE' 20 730 640 70 $WHITE 'Arial Black' 0
word 'DUNLOP' 20 840 560 80 $WHITE 'Times New Roman' 3
word 'BILSTEIN' 20 960 640 120 $WHITE 'Arial Narrow' 1
# Windscreen banner and bonnet lettering.
# Windscreen banner as on the car: white, vsd and NASA in blue boxes at the ends, PORSCHE between.
rect 20 1120 1500 110 $WHITE;rect 20 1120 250 110 $BLUE;word 'vsd' 60 1136 170 70 $WHITE 'Arial Black' 0
word 'PORSCHE' 560 1150 420 52 $BLACK 'Arial' 1;rect 1270 1120 250 110 $BLUE;word 'NASA' 1296 1142 198 64 $WHITE 'Arial Black' 0
word 'Rothmans' 20 1270 900 150 $BLUE 'Times New Roman' 1
word 'Shell' 20 1460 520 160 $WHITE 'Arial' 1
word 'P O R S C H E' 20 1660 1100 90 $WHITE 'Arial' 1
# Shell pecten: yellow scalloped shell with a red outline over a red base.
$cx=1120;$cy=1520
$pts=@();for($i=0;$i -le 40;$i++){$a=[math]::PI*(1-$i/40);$r=112+8*[math]::Cos(14*[math]::PI*$i/40);$pts+=New-Object Drawing.PointF ([single]($cx+$r*[math]::Cos($a))),([single]($cy-$r*[math]::Sin($a)))}
$pts+=New-Object Drawing.PointF ([single]($cx+70)),([single]($cy+100));$pts+=New-Object Drawing.PointF ([single]($cx-70)),([single]($cy+100))
$br=ink $RED;$g.FillPolygon($br,[Drawing.PointF[]]$pts);$br.Dispose()
$in=@();foreach($p in $pts){$in+=New-Object Drawing.PointF ([single]($cx+($p.X-$cx)*.86)),([single]($cy+($p.Y-$cy)*.86))}
$br=ink $YEL;$g.FillPolygon($br,[Drawing.PointF[]]$in);$br.Dispose()
$pen=New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml($RED)),6
for($i=-3;$i -le 3;$i++){$g.DrawLine($pen,[single]$cx,[single]($cy+80),[single]($cx+95*[math]::Sin($i*.42)),[single]($cy-95*[math]::Cos($i*.42)))};$pen.Dispose()
# 959 oval plate on the rear quarter panel.
ellipse 1300 1400 280 160 $WHITE
$pen=New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml($BLACK)),8;$g.DrawEllipse($pen,1306,1406,268,148);$pen.Dispose()
word '959' 1370 1438 140 84 $BLACK 'Arial' 1
# White German registration plates (BB-PW 742), black Shell for the bonnet.
rect 1000 20 560 120 $WHITE;$pen=New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml($BLACK)),5;$g.DrawRectangle($pen,1004,24,552,112);$pen.Dispose();rect 1010 30 40 100 $BLUE;word 'BB-PW 742' 1066 40 470 80 $BLACK 'Arial' 1
rect 1000 180 560 120 $WHITE;$pen=New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml($BLACK)),5;$g.DrawRectangle($pen,1004,184,552,112);$pen.Dispose()
rect 1010 190 40 100 $BLUE;word 'BB-PW 742' 1066 200 470 80 $BLACK 'Arial' 1
word 'Shell' 1010 340 540 180 $BLACK 'Arial Black' 0
# Rear-wing sponsor stack (rect 1000,560-1560,1110 = z -1.87..-1.46, y .90..44 on the car), each
# item placed where it sits on car 186: two Trophee Olympia roundels, BOSCH, RECARO, Shell and
# the white AFRICATOURS plate.
foreach($ox in 1018,1314){ellipse $ox 574 218 147 $WHITE;$pen=New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml('#9a9a9a')),4;$g.DrawEllipse($pen,($ox+4),578,210,139);$pen.Dispose()
 rect ($ox+22) 628 174 40 $RED;word 'OLYMPIA' ($ox+32) 634 154 28 $WHITE 'Arial Black' 0;word 'TROPHEE' ($ox+70) 594 78 18 $BLACK 'Arial' 1;word '1er de l etape' ($ox+56) 680 106 14 $BLACK 'Arial' 0}
word 'BOSCH' 1082 759 232 58 $WHITE 'Arial' 1
word 'RECARO' 1082 841 382 68 $WHITE 'Arial' 0
word 'Shell' 1096 928 321 61 $WHITE 'Arial' 1
rect 1109 1007 291 92 $WHITE;word 'AFRICATOURS' 1121 1033 267 40 $BLUE 'Arial Narrow' 1
# KK Turbolader over the rear wheel arch (rect 1600,560-2040,640 = z -1.44..-1.04, y .91..82).
$tri=@((New-Object Drawing.PointF 1663,566),(New-Object Drawing.PointF 1723,637),(New-Object Drawing.PointF 1603,637))
$br=ink $WHITE;$g.FillPolygon($br,[Drawing.PointF[]]$tri);$br.Dispose();word 'K' 1650 594 26 20 $BLUE 'Arial Black' 0;word 'K' 1650 615 26 18 $BLUE 'Arial Black' 0
word 'Turbolader' 1730 564 299 30 $WHITE 'Arial' 3
# SCHMITTHELM above DUNLOP on the front wings.
word 'SCHMITTHELM' 1600 700 440 50 $WHITE 'Arial Narrow' 1
# Bonnet: blue PORSCHE under Rothmans, and the dark oval sticker ahead of the windscreen.
word 'PORSCHE' 20 1780 900 70 $BLUE 'Arial Black' 0
ellipse 1250 1660 500 240 '#3a3f48';$pen=New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml('#c9c9c9')),6;$g.DrawEllipse($pen,1262,1672,476,216);$pen.Dispose()
word 'Rothmans' 1340 1715 320 70 '#e8e8e8' 'Arial' 1;rect 1400 1810 200 40 '#e8e8e8';word 'RACING' 1420 1816 160 28 '#3a3f48' 'Arial' 1
$b.Save($OutputFile,[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$b.Dispose()
