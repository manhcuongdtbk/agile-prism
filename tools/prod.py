# DOC: product.html phải khớp docs/product.md (#70): sinh lại vào tools/.out rồi so. docs/product.md công khai trên GitHub nên không được có dấu riêng (D27). Đạt thì ra OK; không thì in lý do.
import os,subprocess,sys,filecmp
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(D);T=os.path.join(D,'.out','prod.html')
os.makedirs(os.path.dirname(T),exist_ok=True)
if '<!--'+'riêng-->' in open(os.path.join(R,'docs','product.md')).read(): print('docs/product.md có dấu riêng: nội dung riêng không đưa lên repo, chuyển về tài liệu bàn giao trong Project (D27)'); sys.exit()
subprocess.run([sys.executable,'-W','ignore',os.path.join(D,'mkprod.py'),os.path.join(R,'docs','product.md'),T],check=True,capture_output=True)
print('OK' if filecmp.cmp(T,os.path.join(R,'product.html'),shallow=False) else 'product.html chưa sinh lại từ docs/product.md: chạy python3 tools/mkprod.py')
