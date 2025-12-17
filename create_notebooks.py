import sys

def create_folders(year, start_day, end_day):

    with open('template.txt', 'r') as file:
        template = file.read()

    for day in range(start_day, end_day + 1):
        file_name = f"day_{day}.py"
        format_dict = {
            "year": year,
            "day": day
        }
        contents = template.format(**format_dict) 
        with open(file_name, 'w') as file:
            file.write(contents)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python create_notebooks.py <year> <start_day> <end_day>")
        sys.exit(1)
    
    year = int(sys.argv[1])
    start_day = int(sys.argv[2])
    end_day = int(sys.argv[3])
    create_folders(year, start_day, end_day)