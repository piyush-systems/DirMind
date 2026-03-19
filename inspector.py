import os
import sys


CATEGORIES = {
    "images": ["jpg", "png", "jpeg"],
    "videos": ["mp4", "mkv"],
    "documents": ["pdf", "docx", "txt"],
    "code": ["py", "cpp", "js"],
}


def scan_directory(path, categories):
    file_count = 0
    folder_count = 0
    total_size = 0

    file_types = {}
    folders = []

    largest_file_name = None
    largest_file_size = 0

    category_count = {cat: 0 for cat in categories}
    category_count["others"] = 0

    for entry in os.scandir(path):

        if entry.is_file():
            file_count += 1

            size = os.path.getsize(entry.path)
            total_size += size
            name = entry.name

            # Extension
            ext = name.split(".")[-1].lower() if "." in name else "no_extension"

            # Store extension-wise
            file_types.setdefault(ext, []).append((name, size))

            # Category classification
            matched = False
            for cat, exts in categories.items():
                if ext in exts:
                    category_count[cat] += 1
                    matched = True
                    break

            if not matched:
                category_count["others"] += 1

            # Largest file
            if size > largest_file_size:
                largest_file_size = size
                largest_file_name = name

        elif entry.is_dir():
            folder_count += 1
            folders.append(entry.name)

    return {
        "file_count": file_count,
        "folder_count": folder_count,
        "total_size": total_size,
        "file_types": file_types,
        "folders": folders,
        "largest_file_name": largest_file_name,
        "largest_file_size": largest_file_size,
        "category_count": category_count
    }


def calculate_clutter(category_count, total_files):
    reasons = []

    used_categories = sum(1 for c in category_count if category_count[c] > 0)

    if category_count["others"] > total_files * 0.4:
        reasons.append("Too many uncategorized files")

    if used_categories >= 4:
        reasons.append("Too many mixed file types")

    if total_files > 50:
        reasons.append("Too many files in one folder")

    clutter = (category_count["others"] * 2) + (total_files // 10)
    score = max(0, 100 - clutter)

    return score, reasons


def generate_suggestions(category_count):
    total_files = sum(category_count.values())

    dominant_category = max(category_count, key=category_count.get)
    max_count = category_count[dominant_category]

    if total_files > 0 and max_count >= total_files * 0.8:
        return [f"Folder mostly contains {dominant_category.capitalize()} — looks organized ✅"]

    suggestions = []

    for cat in ["images", "videos", "documents", "code"]:
        if category_count[cat] > 0:
            suggestions.append(
                f"Create '{cat.capitalize()}' folder and move {category_count[cat]} files"
            )

    if category_count["others"] > 0:
        suggestions.append("Review uncategorized files manually")

    return suggestions


def print_report(data, score, reasons, suggestions, path):
    print("\n📁 DIRECTORY REPORT")
    print("=" * 30)
    print(f"🔍 Scanning: {path}")
    print("✅ Scan complete\n")

    print("📊 FILE DISTRIBUTION")
    print("-" * 30)
    for ext in sorted(data["file_types"]):
        print(f".{ext}: {len(data['file_types'][ext])}")

    print("\n📊 CATEGORY DISTRIBUTION")
    print("-" * 30)
    for cat in data["category_count"]:
        print(f"{cat.capitalize()}: {data['category_count'][cat]}")

    print("\n📦 SUMMARY")
    print("-" * 30)
    print("Total files:", data["file_count"])
    print("Total folders:", data["folder_count"])

    if data["total_size"] >= 1024:
        print(f"Total size: {data['total_size']/1024:.2f} KB")
    else:
        print(f"Total size: {data['total_size']} bytes")

    print("\n🧠 FOLDER HEALTH")
    print("-" * 30)
    print(f"Score: {score}/100")

    if reasons:
        print("Reasons:")
        for r in reasons:
            print("-", r)
    else:
        print("Looks well organized ✅")

    print("\n💡 SUGGESTIONS")
    print("-" * 30)

    if suggestions:
        for s in suggestions:
            print("-", s)
    else:
        print("No suggestions needed ✅")


def main():
    if len(sys.argv) < 2:
        path = input("Enter path: ")
    else:
        path = sys.argv[1]

    if not os.path.exists(path):
        print("❌ Path does not exist")
        return

    if not os.path.isdir(path):
        print("❌ Path is not a directory")
        return

    data = scan_directory(path, CATEGORIES)
    score, reasons = calculate_clutter(data["category_count"], data["file_count"])
    suggestions = generate_suggestions(data["category_count"])

    print_report(data, score, reasons, suggestions, path)


if __name__ == "__main__":
    main()