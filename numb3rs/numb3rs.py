import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    # Regular expression to match IPv4 format without leading zeros
    pattern = r"^([1-9]?[0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\." \
              r"([1-9]?[0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\." \
              r"([1-9]?[0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\." \
              r"([1-9]?[0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$"

    # Reject segments with leading zeros like "001"
    if re.search(pattern, ip):
        segments = ip.split(".")
        for segment in segments:
            if segment != str(int(segment)):
                return False
        return True
    return False

if __name__ == "__main__":
    main()
