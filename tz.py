import argparse
import sys
import csv
from tabulate import tabulate


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Формирует отчёт о кликбейтных YouTube-видео из CSV-файлов."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="пути к файлам",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Название отчёта (например: clickbait).",
    )
    return parser.parse_args()


def read_videos(file_paths: list[str]) -> list[dict]:
    videos: list[dict] = []

    for file_path in file_paths:
        try:
            with open(file_path, mode="r", encoding="utf-8", newline="") as csv_file:
                reader = csv.DictReader(csv_file)

                for row in reader:
                    videos.append(
                        {
                            "title": row["title"],
                            "ctr": float(row["ctr"].strip()),
                            "retention_rate": float(row["retention_rate"].strip()),
                        }
                    )

        except FileNotFoundError:
            print(f"Файл не найден: {file_path}", file=sys.stderr)
            continue

    return videos


def build_clickbait_report(videos: list[dict]) -> list[dict]:
    report_rows = [
        video for video in videos if video["ctr"] > 15 and video["retention_rate"] < 40
    ]

    report_rows.sort(key=lambda row: row["ctr"], reverse=True)
    return report_rows


REPORTS = {
    "clickbait": build_clickbait_report,
}


def print_report(rows: list[dict]) -> None:
    headers = ["title", "ctr", "retention_rate"]

    table = [[row["title"], row["ctr"], row["retention_rate"]] for row in rows]

    print(tabulate(table, headers=headers, tablefmt="github"))


def main() -> None:
    args = parse_args()

    videos = read_videos(args.files)

    report_func = REPORTS.get(args.report)

    if not report_func:
        print(f"Неизвестный отчет: {args.report}",file=sys.stderr )
        return

    report_rows = report_func(videos)
    print_report(report_rows)


if __name__ == "__main__":
    main()
