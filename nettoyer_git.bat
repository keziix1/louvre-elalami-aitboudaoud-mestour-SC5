@echo off
git rm --cached --ignore-unmatch data/journal_enquete.txt data/verite_partie.json data/rapport_final.txt
git add .
git commit -m "Retrait des fichiers générés"
git push
pause
