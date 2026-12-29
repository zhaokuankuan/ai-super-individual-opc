# 需安装 PyMuPDF。命令行依次传入源文件、以英文逗号分隔的页码和新文件名。
import sys,fitz
with fitz.open(sys.argv[1]) as src,fitz.open() as result:
 for text in sys.argv[2].split(','):
  if not text.isdigit() or not 1<=int(text)<=len(src):raise SystemExit('页码超出范围')
  i=int(text)-1;result.insert_pdf(src,from_page=i,to_page=i)
 with open(sys.argv[3],'xb') as target:target.write(result.tobytes())
