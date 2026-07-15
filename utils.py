import os


def get_unique_filename(destination_folder, filename):

    name, extension = os.path.splitext(filename)

    counter = 1

    new_filename = filename

    while os.path.exists(os.path.join(destination_folder, new_filename)):
        new_filename = f"{name}_{counter}{extension}"
        counter += 1

    return new_filename