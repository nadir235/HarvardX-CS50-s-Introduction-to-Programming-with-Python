
def main():

    filename = input("File name: ").strip().lower()
    media_types = {
        ".gif": "image/gif",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".pdf": "application/pdf",
        ".txt": "text/plain",
        ".zip": "application/zip"
    }
    for ext, media in media_types.items():
        if filename.endswith(ext):
            print(media)
            return
    print("application/octet-stream")
if __name__ == "__main__":
    main()
