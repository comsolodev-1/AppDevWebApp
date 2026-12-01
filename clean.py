import os, re, shutil, zipfile

INPUT = r"C:\Users\Reyny Mxrk\Downloads\OS"
OUTPUT = r"C:\Users\Reyny Mxrk\Downloads\OS_clean"

def clean(name, data):
    if name == "docProps/core.xml":
        s = data.decode("utf8")
        s = re.sub(r"<dc:title>.*?</dc:title>", "<dc:title></dc:title>", s, flags=re.S)
        s = re.sub(r"<dc:description>.*?</dc:description>", "", s, flags=re.S)
        return s.encode("utf8")
    if re.match(r"word/(document|header\d*|footer\d*)\.xml$", name):
        s = data.decode("utf8")
        s = re.sub(r'(<wp:docPr\b[^>]*?)\sdescr="[^"]*"', r'\1 descr=""', s)
        s = re.sub(r'(<wp:docPr\b[^>]*?)\stitle="[^"]*"', r'\1 title=""', s)
        s = re.sub(r'(<pic:cNvPr\b[^>]*?)\sdescr="[^"]*"', r'\1 descr=""', s)
        return s.encode("utf8")
    return data

for root, _, files in os.walk(INPUT):
    for f in files:
        src = os.path.join(root, f)
        dst = os.path.join(OUTPUT, os.path.relpath(src, INPUT))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if f.lower().endswith(".docx"):
            with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    zout.writestr(item, clean(item.filename, zin.read(item.filename)))
            print("cleaned", f)
        else:
            shutil.copy2(src, dst)
sdadsa
print("Done. Check:", OUTPUT) #asdasddsadsadsagsdgsdfsd