import re

def parse_android_argb(color_string):
    # Regular expression to extract integers from the input
    match = re.match(r'Color\.argb\(\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*\)', color_string)
    if not match:
        raise ValueError("Invalid format. Please enter in the format: Color.argb(a, r, g, b)")
    
    a, r, g, b = map(int, match.groups())
    
    # Ensure values are within 0–255
    if not all(0 <= val <= 255 for val in [a, r, g, b]):
        raise ValueError("ARGB values must be between 0 and 255.")
    
    # Format to #aarrggbb
    return f"#{a:02x}{r:02x}{g:02x}{b:02x}"

def main():
    user_input = input("Enter an Android ARGB color (e.g., Color.argb(255, 172, 185, 166)): ")
    try:
        hex_color = parse_android_argb(user_input)
        print("Converted color:", hex_color)
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
