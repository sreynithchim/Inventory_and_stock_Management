import csv
import os


class FileHandler:
    def __init__(self, folder="data"):
        self._folder = folder
        if not os.path.exists(folder):
            os.makedirs(folder)

    def _path(self, filename):
        return os.path.join(self._folder, filename)

    def read_csv(self, filename):
        rows = []
        file = None
        try:
            file = open(self._path(filename), "r", newline="", encoding="utf-8")
            reader = csv.DictReader(file)
            for row in reader:
                rows.append(row)
        except FileNotFoundError:
            print("(" + filename + " not found - starting empty)")
        finally:
            if file is not None:
                file.close()
        return rows

    def write_csv(self, filename, fields, rows): 
        file = None # Write a list of dictionaries into a CSV file.
        try:
            file = open(self._path(filename), "w", newline="", encoding="utf-8")
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for row in rows:
                writer.writerow(row)
        except OSError as error:
            print("Cannot write " + filename + ": " + str(error))
        finally:
            if file is not None:
                file.close()
