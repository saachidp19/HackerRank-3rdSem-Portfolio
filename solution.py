
def timeConversion(s):
    period = s[-2:]
    hour = int(s[:2])

    if period == "AM":
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f"{hour:02d}" + s[2:8]


if __name__ == '__main__':
    s = input().strip()
    result = timeConversion(s)
    print(result)
