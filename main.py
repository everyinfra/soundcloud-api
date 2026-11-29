"""SoundCloud API 示例（SoundCloud API in Python）。

  python main.py search lofi --out tracks.csv        # 搜曲目 / search tracks
  python main.py track "<曲目链接>" --out track.json # 单曲详情 / track detail
  python main.py artist "<艺人主页>"                 # 艺人资料 / artist profile
  python main.py playlists lofi --out playlists.csv  # 搜歌单 / search playlists
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜曲目 / search tracks")
    s.add_argument("keyword")
    t = sub.add_parser("track", help="单曲详情 / one track")
    t.add_argument("url")
    ar = sub.add_parser("artist", help="艺人资料 / artist profile")
    ar.add_argument("url")
    pl = sub.add_parser("playlists", help="按关键词搜歌单 / search playlists")
    pl.add_argument("keyword")
    for x in (s, t, ar, pl):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "track":
        rows, charged = fetch("track", {"url": a.url})
    elif a.cmd == "artist":
        rows, charged = fetch("artist", {"url": a.url})
    else:
        rows, charged = fetch("search_playlists", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
