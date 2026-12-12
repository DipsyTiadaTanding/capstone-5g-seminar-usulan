SK="$HOME/.claude/skills/ppt-master/scripts"; P=$(ls -d projects/sempro_*)
python -X utf8 build.py && python -X utf8 $SK/svg_quality_checker.py $P --quick-generate --canonical-authoring --stage final --json > cek.txt 2>&1
grep -E "\[ERROR\] <|overflow" cek.txt | cut -c1-200
rm -f out.pptx; python -X utf8 $SK/svg_to_pptx.py $P --quick-generate --no-notes -o out.pptx > ekspor.txt 2>&1; tail -6 ekspor.txt; ls -la out.pptx
python -X utf8 akhir.py; rm -rf r; powershell -NoProfile -ExecutionPolicy Bypass -File render.ps1 "$(cygpath -w $PWD/out.pptx)" "$(cygpath -w $PWD/r)"; python sheet.py; ls r | wc -l
