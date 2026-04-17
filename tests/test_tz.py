import csv
import sys

from tz import build_clickbait_report, read_videos, main


def test_build():
    videos = [
        {"title": "A", "ctr": 10.0, "retention_rate": 30},
        {"title": "B", "ctr": 20.0, "retention_rate": 30},
        {"title": "C", "ctr": 25.0, "retention_rate": 50},
        {"title": "D", "ctr": 18.0, "retention_rate": 35},
    ]

    result = build_clickbait_report(videos)

    assert len(result) == 2

    titles = [v["title"] for v in result]
    assert titles == ["B", "D"]


def test_read_videos(tmp_path):
    file_path = tmp_path / "data.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["title", "ctr", "retention_rate", "views", "likes", "avg_watch_time"]
        )
        writer.writerow(["Video A", "20.0", "30", "1000", "10", "3.2"])

    result = read_videos([str(file_path)])

    assert len(result) == 1
    assert result[0]["title"] == "Video A"
    assert result[0]["ctr"] == 20.0
    assert result[0]["retention_rate"] == 30.0


def test_read_multiple_files(tmp_path):
    file1 = tmp_path / "a.csv"
    file2 = tmp_path / "b.csv"

    for file in [file1, file2]:
        with open(file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(
                ["title", "ctr", "retention_rate", "views", "likes", "avg_watch_time"]
            )
            writer.writerow(["Video", "20.0", "30", "1000", "10", "3.2"])

    result = read_videos([str(file1), str(file2)])

    assert len(result) == 2


def test_main_clickbait(monkeypatch, capsys, tmp_path):
    file_path = tmp_path / "data.csv"

    with open(file_path, "w", encoding="utf-8", newline="") as f:
        f.write(
            "title,ctr,retention_rate,views,likes,avg_watch_time\n"
            "Video A,20,30,100,10,3\n"
        )

    monkeypatch.setattr(
        sys,
        "argv",
        ["app.py", "--files", str(file_path), "--report", "clickbait"],
    )

    main()

    captured = capsys.readouterr()

    assert "Video A" in captured.out