# 把回传卷另存成 docx（贴给正在管 v10.49.1 的那个云端窗口；2026-12-29 11:02 纽约时间）

> 研究者只能用 docx 取回传。这个小工具把已经打好的回传卷原样另存成 docx，一个字不改。它只读回传目录，只写 `Transfer2me/docx/` 和 `tools/docx/`，几秒钟 CPU，不用显卡。**正在跑的 v10.49.1 照常跑，别停、别重起、别改包里的文件。** 开工语里“严禁手工打包 docx/tar”说的是自己拼的包，这一个不算。

**第一步，现在就做**：写出小工具，核对校验码，把 v10.24 的回传转成 docx。

```bash
T=/data/zxyan/paper/opd/tools/docx; R=/data/zxyan/paper/opd/Transfer2me; mkdir -p "$T"
echo "9e39a5b0f41f679d804765eed5a3d0b810e56d5cae2e4586665b744afd2d45d4  $T/ret_docx.py" | sha256sum -c --quiet 2>/dev/null || cat > "$T/ret_docx.py" <<'RET_DOCX_END'
#!/usr/bin/env python3
"""ret_docx.py：把打好的回传卷原样另存一份 docx（一行一段，一个字不改），给只能取 docx 的研究者用；同名再放一份 txt。
用法：python3 -I ret_docx.py <放着回传 .md 的目录> <放 docx 的目录>
只用标准库；原卷只读；写完逐份读回来和原卷比，不一样就不留那一份，退出码 1。"""
import re, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape, unescape

X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
P, O = "http://schemas.openxmlformats.org/package/2006/", "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
W, A = "http://schemas.openxmlformats.org/wordprocessingml/2006/main", "application/vnd.openxmlformats-officedocument.wordprocessingml."
PARTS = {
    "[Content_Types].xml": f'{X}<Types xmlns="{P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        f'<Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="{A}document.main+xml"/>'
        f'<Override PartName="/word/styles.xml" ContentType="{A}styles+xml"/></Types>',
    "_rels/.rels": f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}/officeDocument" Target="word/document.xml"/></Relationships>',
    "word/_rels/document.xml.rels": f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}/styles" Target="styles.xml"/></Relationships>',
    "word/styles.xml": f'{X}<w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Consolas" w:eastAsia="SimSun" w:hAnsi="Consolas"/>'
        '<w:noProof/><w:sz w:val="14"/></w:rPr></w:rPrDefault></w:docDefaults></w:styles>'}


def para(line):
    return '<w:p><w:r><w:t xml:space="preserve">' + escape(line).replace("\t", '</w:t><w:tab/><w:t xml:space="preserve">') + "</w:t></w:r></w:p>"


def back(path):
    x = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    one = lambda p: "".join("\t" if q == "<w:tab/>" else unescape(re.sub(r"<[^>]+>", "", q)) for q in re.findall(r"<w:t [^>]*>[^<]*</w:t>|<w:tab/>", p))
    return "\n".join(one(p) for p in re.findall(r"<w:p>.*?</w:p>", x))


def main(src, dst):
    src, dst, bad = Path(src), Path(dst), 0
    vols = sorted(p for p in src.glob("*.md") if p.is_file() and p.name != "README.md")
    if not vols:
        raise SystemExit(f"没有回传卷：{src}")
    dst.mkdir(parents=True, exist_ok=True)
    for v in vols:
        t, out = v.read_bytes().decode("utf-8"), dst / (v.stem + ".docx")
        (dst / (v.stem + ".txt")).write_bytes(t.encode("utf-8"))
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for name, body in PARTS.items():
                z.writestr(name, body)
            z.writestr("word/document.xml", f'{X}<w:document xmlns:w="{W}"><w:body>' + "".join(map(para, t.split("\n"))) + "<w:sectPr/></w:body></w:document>")
        ok = not re.search(r"[\x00-\x08\x0b-\x1f\ufffe\uffff]", t) and back(out) == t
        bad += not ok
        print("OK  " if ok else "不一样，删掉：", out.name, len(t), "字")
        if not ok:
            out.unlink()
    print(f"共 {len(vols)} 份，在 {dst}；docx 能直接下载就取 docx，只能复制就打开同名的 txt 全选复制")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
RET_DOCX_END
if echo "9e39a5b0f41f679d804765eed5a3d0b810e56d5cae2e4586665b744afd2d45d4  $T/ret_docx.py" | sha256sum -c; then python3 -I "$T/ret_docx.py" "$R/Transfer2me-V10.24/md" "$R/docx"
else echo "STOP 小工具抄坏了，没有跑；把这一行告诉研究者"; fi
```

`Transfer2me-V10.24/md` 不在，就只读地找一下 `Transfer2me/` 底下哪个目录里有 `probe-v10-24-r4-V01.md`，换成那个目录再跑；找不到就告诉研究者，不要重打回传。

**第二步，记下来，v10.49.1 交回以后做**：它的正式回传打完（`md/` 里出现 `RETURNED.json`）跑一次；后来又出了补件（`supp-*`）、`Rfix` 或 `PURGE`，再各跑一次。

```bash
T=/data/zxyan/paper/opd/tools/docx; R=/data/zxyan/paper/opd/Transfer2me; python3 -I "$T/ret_docx.py" "$R/Transfer2me-V10.49.1/md" "$R/docx"
```

**每次跑完告诉研究者**：docx 在哪个目录、这次有哪几份。v10.24 现在只要取一份：`probe-v10-24-r4-V01.docx`。
