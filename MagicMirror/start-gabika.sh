#!/bin/bash
cd ~/MagicMirror
cp config/config-gabika.js config/config.js
DISPLAY=:0 npm start
