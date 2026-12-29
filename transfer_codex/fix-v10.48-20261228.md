v10.48 有一处已知的小毛病，本机已经复现，补法也试过。只在第 14 小时以后才会碰到：调度件去问“这一格起过没有”，用的函数 `begun` 在这一版里漏带了，于是 P-TIME 的调度件带着下面这句报错停下，后面的计分和回传要空等到第 17 小时。

```
AttributeError: module 'v1035_native' has no attribute 'begun'
```

请先看 P-TIME 的调度日志。没有这句报错就什么都不用做，照原来的开工语继续。

有这句，就按包里 `probe/云端改代码指南.md` 第 3 节的办法修一次（`cloudfix.py can` → `begin` → 改副本 → `apply`），只改 `probe/scripts/exp/seal/v1035_native.py`，在文件末尾加上这一个函数，别的一个字都不动：

```python

def begun(root,cid):
    """A timing cell that has had a start of its own, whatever became of it."""
    return any(re.fullmatch(r"r1-a[1-9][0-9]*",q.name) and q.is_dir() for q in (Path(root)/"P-TIME"/cid).glob("r1-a*"))
```

- 它只看结果目录里有没有这一格的起跑记录，不碰引擎、参数、计时和判式。已经跑完的格照样算数，不重跑。
- 换进去以后让调度件接着走：到点的格会记成“过了停开新格的钟点”，然后照常计分、回传。
- 工具不让换，或者换了还是停，就不要再试：直接按开工语做计分和回传，把调度日志一起带回来。
