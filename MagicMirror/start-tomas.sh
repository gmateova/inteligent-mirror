#!/bin/bash
cd ~/MagicMirror
cp config/config-tomas.js config/config.js
DISPLAY=:0 npm start
