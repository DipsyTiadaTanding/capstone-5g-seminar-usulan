param($f,$out)
New-Item -ItemType Directory -Force $out | Out-Null
$a=New-Object -ComObject PowerPoint.Application; $n=$a.Presentations.Count
$p=$a.Presentations.Open($f,-1,0,0); $p.Export($out,'PNG',1280,720); $p.Close()
if($n -eq 0){$a.Quit()}
