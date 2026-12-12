param($f,$out)
$a=New-Object -ComObject PowerPoint.Application; $n=$a.Presentations.Count
$p=$a.Presentations.Open($f,-1,0,0); $p.SaveAs($out,32); $p.Close()
if($n -eq 0){$a.Quit()}
