#!/usr/bin/env python3
"""从云端各计时格的 reward.jsonl 抽出每条回答的到达、打完时刻和词元数。只读日志，不碰 GPU，不装东西，几秒跑完。
用法：python3 pull_tail.py <结果根目录>... [-o 输出文件]
  结果根目录就是各包 probe/paths.json 里的 "results"。给 v10.10 和 v10.12 两个即可。
输出：一个 tsv（约 0.7 MB）。不含路径、用户名、题目和回答文字。"""
import argparse, collections, json, os, re, sys

KEEP = re.compile(r"^(sstar|h62|sstar2|sstar8|sstar16)-b\d+$")   # 常驻教师的格；让出已有池内计时


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("-o", "--out", default="tail-arrivals.tsv")
    ap.add_argument("--any-cell", action="store_true", help="不按格名筛（只用于自测）")
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        sys.exit("输出文件已存在，请换名：" + a.out)
    lines, notes, seen = [], [], 0
    for ri, root in enumerate(a.roots):
        base = os.path.join(root, "P-TIME")
        if a.any_cell:
            base = root
        if not os.path.isdir(base):
            notes.append("# 没有目录：第 %d 个根下的 P-TIME" % (ri + 1)); continue
        for d, sub, files in sorted(os.walk(base)):
            sub.sort()
            if "reward.jsonl" not in files:
                continue
            rel = os.path.relpath(d, base).split(os.sep)
            cell = rel[0]
            if not a.any_cell and not KEEP.match(cell):
                continue
            tag = "R%d/%s" % (ri + 1, "/".join(rel[:2]))
            steps, bad, retry = collections.defaultdict(list), 0, 0
            with open(os.path.join(d, "reward.jsonl"), encoding="utf-8", errors="replace") as f:
                for ln in f:
                    try:
                        r = json.loads(ln)
                    except ValueError:
                        bad += 1; continue
                    if r.get("t_done") is None or r.get("t_req") is None or not r.get("tokens") or r.get("n") != 1:
                        continue
                    retry += (r.get("attempts") or 1) > 1
                    steps[r.get("step")].append((r["t_req"], r["t_done"], r["tokens"], r.get("response_length")))
            lines.append("# 格 %s 步 %d 条 %d 坏行 %d 重试过 %d" % (tag, len(steps), sum(map(len, steps.values())), bad, retry))
            for s in sorted(steps, key=lambda x: (x is None, x)):
                v = sorted(steps[s]); t0 = v[0][0]; seen += len(v)
                lines.append(">%s\t%s\t%d" % (tag, s, len(v)))
                lines += ["%d\t%d\t%d\t%s" % (round((q - t0) * 1e3), round((e - t0) * 1e3), n, m) for q, e, n, m in v]
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("# 列：到达毫秒 打完毫秒 词元(提示+回答) 回答词元；> 行是 格 步 条数，时刻以该步第一条到达为 0\n")
        f.write("\n".join(notes + lines) + "\n")
    print("写好 %s：%d 条，%d 字节" % (a.out, seen, os.path.getsize(a.out)))
    return 0 if seen else 1


if __name__ == "__main__":
    sys.exit(main())
